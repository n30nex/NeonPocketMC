#!/usr/bin/env python3
"""Build one isolated suite project, or list the complete Actions matrix."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
BUILDS = json.loads((ROOT / "scripts/builds.json").read_text())
SOLAR_CORE = "https://github.com/IoTThinks/powersaving-arduino-lib/releases/download/2.0.17/esp32-2.0.17.zip"
SOLAR_SHA256 = "48b6ef1fd5b45d4560ea35672dd7e7f10a1c7157d30e70a63dcfba1c984e0936"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def matrix():
    jobs = []
    for target, entries in BUILDS.items():
        require(re.fullmatch(r"[a-z0-9-]+", target), "Invalid target")
        for env, profile in entries.items():
            require(re.fullmatch(r"[a-zA-Z0-9_]+", env), "Invalid environment")
            jobs.append(dict(target=target, env=env, package=profile is not None))
    return jobs


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def revision():
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()


def is_nrf(env):
    return env.startswith(("heltec_rc52_", "neonpocket_ulp_rc52_", "neonpocket_ulp_rak",
                           "neonpocket_ulp_xiao_nrf"))


def verify_images(target, env, folder):
    if is_nrf(env):
        image = (folder / "firmware.uf2").read_bytes()
        require(image and len(image) % 512 == 0, "Invalid UF2 size")
        first = 0x27000 if env == "neonpocket_ulp_xiao_nrf52840" else 0x26000
        for pos in range(0, len(image), 512):
            magic, magic2, flags, addr, length, index, count, family = struct.unpack_from("<8I", image, pos)
            require((magic, magic2) == (0x0A324655, 0x9E5D5157)
                    and struct.unpack_from("<I", image, pos + 508)[0] == 0x0AB16F30, "Bad UF2 magic")
            require(index == pos // 512 and count == len(image) // 512 and 0 < length <= 476,
                    "Bad UF2 block")
            require(flags & 0x2000 and family == 0xADA52840, "Wrong nRF family")
            require(first <= addr and addr + length <= 0x100000 and (index or addr == first),
                    "Wrong nRF application range")
        require((folder / "firmware.hex").stat().st_size > 0, "Missing HEX data")
        return ("firmware.uf2", "firmware.hex")

    app = (folder / "firmware.bin").read_bytes()
    merged = (folder / "firmware-merged.bin").read_bytes()
    require(len(app) > 4 and app[0] == 0xE9, "Invalid ESP application")
    require(merged[0x10000:0x10000 + len(app)] == app, "Mismatched recovery image")
    if target.startswith("heltec-"):
        require(len(app) < 3 * 1024**2, "Heltec app exceeds budget")
    if target.startswith("rcc6-"):
        require(app[2] == 2 and len(merged) < 0xC90000, "Invalid RCC6 DIO or recovery layout")
    if target == "rcc6-headless-companion":
        require(b"NeonPocketMC RCC6 Headless 1.0.0-rc.5 mode=" in app, "Missing headless marker")
    return ("firmware.bin", "firmware-merged.bin")


def build(target, env, output):
    profile = BUILDS[target][env]
    project = ROOT / "targets" / target
    folder = project / ".pio" / "build" / env
    sha = revision()
    settings = dict(os.environ, ULTIMATE_BUILD_SHA=sha, GIT_TAG_VERSION="candidate-" + sha[:12])

    def run(*args):
        subprocess.run(args, cwd=project, env=settings, check=True)

    local = project / "platformio.local.ini"
    require(not local.exists(), "Start from a clean target without local overrides")
    solar = env == "heltec_v4_solar_companion_ble"
    with TemporaryDirectory() as temp:
        if solar:
            core = Path(temp) / "esp32-2.0.17.zip"
            run("curl", "-fsSL", "--retry", "3", SOLAR_CORE, "-o", core)
            require(digest(core) == SOLAR_SHA256, "Solar core checksum mismatch")
            with local.open("x", encoding="utf-8") as config:
                config.write(f"[env:{env}]\nplatform_packages = framework-arduinoespressif32 @ {core.as_uri()}\n")
        try:
            pio = ["pio", "run", "-e", env]
            if is_nrf(env):
                run(*pio)
                run(*pio, "-t", "create_uf2")
            elif target in ("rcc6-companion", "rcc6-headless-companion"):
                run(*pio)
                run(sys.executable, "tools/merge_rcc6_image.py", "--bootloader", folder / "bootloader.bin",
                    "--partitions", folder / "partitions.bin", "--app", folder / "firmware.bin",
                    "--output", folder / "firmware-merged.bin")
            elif env.startswith("Heltec_t114_"):
                run(*pio)
            else:
                run(*pio, "-t", "mergebin")
        finally:
            if solar:
                local.unlink()

    require((folder / "firmware.elf").stat().st_size > 0, "Missing ELF")
    if profile is None:
        print(f"{target}/{env} passed as a regression build")
        return
    if target == "rcc6-companion":
        run(sys.executable, "tools/verify_ultimate_artifact.py",
            "--app", folder / "firmware.bin", "--merged", folder / "firmware-merged.bin",
            "--bootloader", folder / "bootloader.bin", "--partitions", folder / "partitions.bin",
            "--elf", folder / "firmware.elf", "--sha", sha, "--version", "2.3.0-rc.7")
    files = verify_images(target, env, folder)
    output.mkdir(parents=True)
    for name in files:
        shutil.copyfile(folder / name, output / name)
    report = dict(target=target, env=env, profile=profile, sha=sha,
                  files={name: digest(output / name) for name in files})
    (output / "build.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {target}/{env} at {sha}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", action="store_true")
    parser.add_argument("--target", choices=BUILDS)
    parser.add_argument("--env")
    parser.add_argument("--out", type=Path, default=ROOT / "dist" / "image")
    args = parser.parse_args()
    if args.matrix:
        print(json.dumps({"include": matrix()}, separators=(",", ":")))
    elif args.target and args.env in BUILDS[args.target]:
        build(args.target, args.env, args.out)
    else:
        parser.error("Select a target and environment from builds.json")
