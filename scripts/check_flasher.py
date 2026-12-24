#!/usr/bin/env python3
"""Exercise the pinned flasher against the published suite and unsigned CI images."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from build_firmware import ROOT, BUILDS, digest, require, revision


def run(*args):
    subprocess.run(args, check=True)


def profiles(data):
    for device in data["devices"]:
        for item in device["profiles"]:
            yield device["id"] + "/" + item["id"], item.get("product", device["product"]), item


def published(suite, cache):
    cache.mkdir(parents=True, exist_ok=True)
    assets = [a for p in suite["products"] for a in p["artifacts"]]

    def verify(asset):
        name = asset["name"]
        url = asset["url"]
        require(re.fullmatch(r"[\w.-]+", name) and name not in (".", ".."), "Invalid asset name")
        require(re.fullmatch(r"https://github\.com/n30nex/[\w-]+/releases/download/[^/]+/[^/]+", url)
                and url.endswith("/" + name), "Invalid download URL")
        path = cache / name
        if not path.exists():
            run("curl", "-fsSL", "--retry", "3", "--max-time", "120", "-o", path, url)
        require(path.stat().st_size == asset["size"] and digest(path) == asset["sha256"],
                f"Published asset mismatch: {name}")

    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(verify, assets))
    print(f"Verified {len(assets)} historical downloads")
    tools = ROOT / "targets/rcc6-companion/tools"
    signed, = (cache / a["name"] for a in assets if a["name"].endswith(".npu"))
    run(sys.executable, tools / "package_ultimate_ota.py", "verify",
        "--package", signed, "--public-key", tools / "ultimate_ota_public.pem")


def check(flasher, cache, candidate=None):
    suite = json.loads((ROOT / "catalog.json").read_bytes())
    settings = json.loads((flasher / "profiles.json").read_bytes())
    live = json.loads((flasher / "catalog.json").read_bytes())
    published(suite, cache)
    with TemporaryDirectory() as tmp:
        site = Path(tmp)
        config, catalog, result = (site / n for n in ("profiles.json", "suite.json", "catalog.json"))

        def render(files=None):
            config.write_text(json.dumps(settings), encoding="utf-8")
            catalog.write_text(json.dumps(suite), encoding="utf-8")
            options = ["--firmware-dir", files] if files else []
            run(sys.executable, flasher / "scripts/build_catalog.py", "--suite", catalog,
                "--profiles", config, "--output", result, *options)
            if files:
                run(sys.executable, flasher / "deploy/server.py", "--site", site, "--self-test")
            return json.loads(result.read_bytes())

        # Check every route and override, including products released outside this suite.
        metadata = deepcopy(live)
        for _, _, item in profiles(metadata):
            for kind in ("update", "recovery", "bridge", "update_boot"):
                if kind in item:
                    item[kind].pop("md5")
                    item[kind].pop("local_url")
        require(render() == metadata, "Flasher metadata drift")
        print(f"Matched all {len(list(profiles(live)))} flasher profiles")

        # Exercise the flasher's hashing and proxy paths on all migrated products.
        for device in settings["devices"]:
            device["profiles"] = [q for q in device["profiles"]
                                  if q.get("product", device["product"]) in BUILDS]
        settings["devices"] = [d for d in settings["devices"] if d["profiles"]]
        settings["products"] = []
        current = {key: q for key, _, q in profiles(live)}
        rendered = render(cache)
        for key, _, item in profiles(rendered):
            require(item == current[key], f"Published flasher profile changed: {key}")
        expected = {key: product for key, product, _ in profiles(rendered)}
        slots = [slot for builds in BUILDS.values() for slot in builds.values() if slot]
        require(len(slots) == len(expected) and set(slots) == expected.keys(), "Incomplete profile matrix")
        if candidate is None:
            return

        index = json.loads((candidate / "candidate.json").read_bytes())
        require(index["candidate_only"] and index["suite_commit"] == revision(), "Wrong candidate revision")
        require(index["profiles"].keys() == expected.keys(), "Incomplete candidate")
        products = {p["id"]: p for p in suite["products"] if p["id"] in BUILDS}
        suite["products"] = list(products.values())
        suite["suite_version"] = "unpublished-" + revision()
        for product in products.values():
            product.update(commit=revision(), repository="https://candidate.invalid",
                           release="https://candidate.invalid/preview", tag="unsigned", artifacts=[])
        for key, target, item in profiles(settings):
            entry = index["profiles"][key]
            require(entry["product"] == target and BUILDS[target][entry["environment"]] == key,
                    f"Wrong build routed to {key}")
            for kind in ("update", "recovery"):
                if kind in item:
                    image = entry["images"][kind]
                    name = image["name"]
                    require(Path(name).name == name and name.endswith(Path(item[kind]).suffix),
                            f"Wrong file type for {key}")
                    item[kind] = name
                    products[target]["artifacts"].append(dict(image, url="https://candidate.invalid/" + name))
        preview = render(candidate)
        for key, _, item in profiles(preview):
            for kind in ("update", "recovery"):
                if kind in item:
                    require(item[kind].get("address") == current[key][kind].get("address"),
                            f"Changed write address for {key}")
        print(f"Verified {len(expected)} migrated profiles with fresh images")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("flasher", type=Path)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--candidate", type=Path)
    args = parser.parse_args()
    check(args.flasher.resolve(), args.cache.resolve(), args.candidate)
