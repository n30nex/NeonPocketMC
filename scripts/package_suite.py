#!/usr/bin/env python3
"""Collect exact-revision Actions images into an unsigned, non-publishing suite bundle."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
from zipfile import ZipFile, ZIP_DEFLATED

from build_firmware import ROOT, BUILDS, digest, require, revision, verify_images


def configurators(out, sha):
    for name in ("rc52-server", "rcc6-server", "ulp-solar-repeaters"):
        project = ROOT / "targets" / name
        path = out / f"{name}-configurator.zip"
        with ZipFile(path, "x", ZIP_DEFLATED) as archive:
            if name == "rc52-server":
                for item in ("Configure-RC52-Room-Windows.cmd", "configure-rc52-room-linux.sh",
                             "scripts/configure_rc52_room.py", "README.md"):
                    archive.write(project / item, item)
            elif name == "rcc6-server":
                for item in ("Configure-RCC6-Windows.cmd", "configure-rcc6-linux.sh",
                             "scripts/configure_rcc6.py"):
                    archive.write(project / item, item)
                archive.write(project / "README.md", "SETUP_AND_HELP.md")
                archive.write(ROOT / "scripts/rcc6-quick-start.txt", "QUICK_START.txt")
                archive.writestr("BUILD_INFO.txt", f"Suite commit: {sha}\nProject: targets/{name}\n")
            else:
                for item in ("configure_ulp.py", "configure-ulp-windows.bat",
                             "configure-ulp-linux.sh", "requirements.txt"):
                    archive.write(project / "tools" / item, item)
        with ZipFile(path) as archive:
            require(archive.testzip() is None, f"Bad archive {path}")


def package(images, out):
    sha = revision()
    out.mkdir(parents=True)
    profiles = {}
    for target, builds in BUILDS.items():
        project = ROOT / "targets" / target
        source = out / f"{target}-source-{sha}.zip"
        subprocess.run(["git", "archive", "--format=zip", "--output", source,
                        f"{sha}:targets/{target}"], cwd=ROOT, check=True)
        if target == "heltec-v42-solar-companion":
            shutil.copyfile(project / "docs/SOLAR_BLE.md", out / "Solar-START_HERE.md")
            shutil.copyfile(project / "license.txt", out / "Solar-LICENSE.txt")
        for env, profile in builds.items():
            if profile is None:
                continue
            require(profile not in profiles, f"Ambiguous mapping for {profile}")
            src = images / f"image-{target}-{env}"
            report = json.loads((src / "build.json").read_bytes())
            files = verify_images(target, env, src)
            expected = dict(target=target, env=env, profile=profile, sha=sha,
                            files={name: digest(src / name) for name in files})
            require(report == expected, f"Stale, misrouted or corrupted build for {target}/{env}")
            roles = ("update", "hex") if files[0].endswith(".uf2") else ("update", "recovery")
            paths = {}
            for role, original in zip(roles, files, strict=True):
                # Never put new bytes under a published version's filename.
                name = f"{target}-{env}-{role}{Path(original).suffix}"
                path = out / name
                shutil.copyfile(src / original, path)
                paths[role] = dict(name=name, size=path.stat().st_size, sha256=digest(path))
            profiles[profile] = dict(product=target, environment=env, images=paths)

    require({p.name for p in images.iterdir()} == {
        f"image-{entry['product']}-{entry['environment']}" for entry in profiles.values()
    }, "Unexpected build output in input directory")
    configurators(out, sha)
    manifest = dict(schema=1, candidate_only=True, suite_commit=sha, profiles=profiles)
    (out / "candidate.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    sums = "".join(f"{digest(path)}  {path.name}\n" for path in sorted(out.iterdir()))
    (out / "SHA256SUMS.txt").write_text(sums, encoding="ascii", newline="\n")
    print(f"Verified {len(profiles)} candidate profiles at {sha}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    package(args.images.resolve(), args.out.resolve())
