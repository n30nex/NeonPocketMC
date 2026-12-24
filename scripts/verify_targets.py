#!/usr/bin/env python3
"""Run product source checks from a plain suite checkout, without hardware."""

import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TARGETS = ROOT / "targets"
HELTEC_CHECKS = (
    ("scripts/verify_neonpocket_mono.py",),
    ("scripts/verify_ultimate_mono.py",),
)
CHECKS = {
    "heltec-v3-companion": HELTEC_CHECKS,
    "heltec-v4-companion": HELTEC_CHECKS,
    "heltec-v42-solar-companion": HELTEC_CHECKS,
    "rc52-companion": (),
    "rc52-headless-companion": (),
    "rc52-server": (
        ("scripts/configure_rc52_room.py", "--self-test"),
        ("scripts/verify_rc52_demoscene_splash.py",),
    ),
    "rcc6-companion": (
        ("examples/companion_radio/ui-new/verify_demoscene_splash.py",),
        ("tools/verify_ultimate_source.py",),
    ),
    "rcc6-headless-companion": (("scripts/verify_rcc6_headless.py",),),
    "rcc6-server": (
        ("scripts/verify_rcc6_room_server.py",),
        ("scripts/configure_rcc6.py", "--self-test"),
    ),
    "ulp-solar-repeaters": (
        ("scripts/verify_ulp_release.py",),
        ("tools/configure_ulp.py", "--self-test"),
        ("scripts/test_ulp_serial.py",),
    ),
}


def main():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    expected = {p["id"] for p in catalog["products"] if p["id"] != "deskos-d1l-client"}
    actual = {p.parent.name for p in TARGETS.glob("*/platformio.ini")}
    if expected != actual or expected != CHECKS.keys():
        raise SystemExit(f"Target mismatch: catalog={expected}, projects={actual}, checks={set(CHECKS)}")

    for target, commands in CHECKS.items():
        project = TARGETS / target
        for name in ("README.md", "license.txt", "src", "variants", "test"):
            if not (project / name).exists():
                raise SystemExit(f"{target} is missing {name}")
        print(f"Checking {target}", flush=True)
        for command in commands:
            subprocess.run([sys.executable, *command], cwd=project, check=True)
    print(f"Verified {len(actual)} firmware projects")


if __name__ == "__main__":
    main()
