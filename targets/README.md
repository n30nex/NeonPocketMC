# Working on firmware

A plain clone includes these ten independent PlatformIO projects from nine repositories. Choose a project by the product ID in [the catalog](../catalog.json). Each directory contains its own source, dependencies, tests, board definitions and license notices. DeskOS and the web flasher remain separate projects.

## Build and test

Run the two suite checks from the repository root. For a local build, change into the appropriate project first. This example builds the Heltec V3 BLE companion without flashing a device.

```sh
python scripts/verify_catalog.py
python scripts/verify_targets.py
cd targets/heltec-v3-companion
pio test -e native
pio run -e heltec_v3_neonpocket_companion_ble
```

The [host workflow](../.github/workflows/targets.yml) runs PlatformIO tests and checks embedded web assets for the products that use them. The nested `.github/workflows/` files document each product's original build steps. GitHub runs the workflows in the suite root. For V4.2 solar, follow the [pinned power-saving core setup](heltec-v42-solar-companion/.github/workflows/neonpocket-build.yml) before building.

## Import revisions

These links identify the original commits and their histories. Each project came from the listed branch at the time of import. The solar branch and standard V4 branch support different power configurations.

| Project | Source commit | Branch |
| --- | --- | --- |
| [heltec-v3-companion](heltec-v3-companion/) | [NeonPocketMC-Heltec-V3 @ cb006ca20](https://github.com/n30nex/NeonPocketMC-Heltec-V3/commit/cb006ca2074feb766d04cf7f5d32632c1dbd930a) | `main` |
| [heltec-v4-companion](heltec-v4-companion/) | [NeonPocketMC-Heltec-V4 @ 3bc4fbffa](https://github.com/n30nex/NeonPocketMC-Heltec-V4/commit/3bc4fbffae632859976550afff597d5954e05a2c) | `main` |
| [heltec-v42-solar-companion](heltec-v42-solar-companion/) | [NeonPocketMC-Heltec-V4 @ 183a0eec4](https://github.com/n30nex/NeonPocketMC-Heltec-V4/commit/183a0eec45e440f9cd0a496884e5a3247a90c78d) | `codex/heltec-v42-solar-ble` |
| [rc52-companion](rc52-companion/) | [NeonPocketMC-RC52 @ 1290c7e68](https://github.com/n30nex/NeonPocketMC-RC52/commit/1290c7e6830a392afe0d2bef8c40128cf73930a0) | `main` |
| [rc52-headless-companion](rc52-headless-companion/) | [NeonPocketMC-RC52-Headless @ 7e18f04ef](https://github.com/n30nex/NeonPocketMC-RC52-Headless/commit/7e18f04ef776d481fb67e65fd8c685ccce82ef5d) | `main` |
| [rc52-server](rc52-server/) | [NeonPocketMC-RC52-Repeater @ c6567f56d](https://github.com/n30nex/NeonPocketMC-RC52-Repeater/commit/c6567f56ddb9ab6835c1f9cc343bb3ddcc3c1379) | `main` |
| [rcc6-companion](rcc6-companion/) | [NeonPocketMC-RCC6 @ 125e35b97](https://github.com/n30nex/NeonPocketMC-RCC6/commit/125e35b9764eccf1c45961e5137e446e8b5c0d24) | `main` |
| [rcc6-headless-companion](rcc6-headless-companion/) | [NeonPocketMC-RCC6-Headless @ b3ff9d156](https://github.com/n30nex/NeonPocketMC-RCC6-Headless/commit/b3ff9d1564d9a304b1eafb034e23cb0ce08ed1cc) | `main` |
| [rcc6-server](rcc6-server/) | [NeonPocketMC-RCC6-Repeater @ 2b82d8261](https://github.com/n30nex/NeonPocketMC-RCC6-Repeater/commit/2b82d826109dc4418f4dea58fb84fea16e814db1) | `main` |
| [ulp-solar-repeaters](ulp-solar-repeaters/) | [NeonPocketMC-ULP-Solar-Repeaters @ c12d218cf](https://github.com/n30nex/NeonPocketMC-ULP-Solar-Repeaters/commit/c12d218cf956ccca0186cc1e91f628f4857786de) | `main` |

The RCC6 server import omits two editor debug logs and the unconfigured `.meshlog-review` Git link. All other files and modes match the linked revisions at import. A [separate formatting pass](https://github.com/n30nex/NeonPocketMC/commit/1e88327c20192fecce5994ffde63245d680a5213) normalized inherited whitespace.

For a byte-for-byte comparison, use the [original import](https://github.com/n30nex/NeonPocketMC/commit/10bf8094) before that pass. For example, compare `git rev-parse 10bf8094:targets/rc52-server` in a checkout of the review branch with `git rev-parse c6567f56d^{tree}` in the original RC52 Repeater clone. The two Git tree IDs agree.

## Release handoff

The three RC52 projects and the RCC6 server include changes newer than their catalog pins. For a released build, use its `submodule` path and `commit` in [catalog.json](../catalog.json). Existing release links, installers and checksums still resolve through their original repositories.

Before retiring a source repository, reconcile pending changes, run its board builds and packaging checks from the suite, and validate the resulting files and checksums in the flasher. Keep signing in its existing release environment until an explicit migration. Retain existing download URLs and the original repositories for historical source pins.
