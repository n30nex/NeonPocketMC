# Rehearse a suite release

Use **Actions → Suite release rehearsal → Run workflow** on a reviewed branch. Pull requests that change the build inputs also run the [workflow](../.github/workflows/firmware.yml). It has read-only repository permissions, uses GitHub-hosted runners and requires no signing credentials. It cannot publish a release or deploy the flasher.

1. The plan checks the release catalog, pinned Git links and development projects. Each build checks out the exact requested commit. A pull request uses its head SHA.
2. [builds.json](../scripts/builds.json) maps each PlatformIO environment to a flasher device and profile. The 13 entries with a null value are regression builds. Only the 38 mapped builds produce packages. Identical environment names in different projects remain isolated.
3. The package job checks the revision and hashes for each input and assembles an unsigned candidate. It checks all published suite assets, including the historical RCC6 OTA signature, and exercises the pinned flasher's catalog builder and proxy checks with the new images. All 45 existing profile definitions must still match. Binary rehearsal covers the 38 suite profiles. DeskOS, WDG and MeshGangs continue to use their own releases and are outside this binary rehearsal.
4. Download the Actions artifact named `unsigned-suite-<commit>` within 14 days. After extracting, run `sha256sum -c SHA256SUMS.txt` inside the directory. Check `candidate.json` for the commit, product, environment, device/profile and separate image hashes. The package also includes per-project source archives, three configurators and the solar instructions.

Use a fresh checkout for each isolated build. For example, with Python 3.12 and PlatformIO installed, run

```sh
python scripts/build_firmware.py --matrix
python scripts/build_firmware.py --target heltec-v3-companion --env heltec_v3_neonpocket_companion_ble
```

A mapped build writes to `dist/image/` by default. Pass a new directory through `--out` for additional builds. The solar job checks the external core archive against the original SHA-256 before using a temporary override. Source checks, host tests and WebUI checks run separately.

## Promotion boundary

The candidate manifest is for review. Keep it out of the live flasher. The preview builder uses temporary files and non-routable addresses. Existing `catalog.json`, `firmware/` pins, tags and installer links continue to define public releases. The flasher consumes the catalog on `main`. Updating a catalog entry is a separate release decision.

For a future release, rebuild on the exact approved commit after merge. A squash merge creates a new SHA. Verify the board, bootloader, update and recovery offsets, storage preservation, device operation and recovery path before promotion. Keep the RCC6 Ultimate Web signing operation in [NeonPocketMC-RCC6](https://github.com/n30nex/NeonPocketMC-RCC6). The suite verifies the existing signed package with the public key. It never signs an image, copies signing credentials or pairs a historical signature with new bytes.

When changing product pins, update the relevant target mappings and the pinned flasher commit in the workflow together. Reconcile open product changes before switching release ownership. If the rehearsal fails, discard its temporary artifacts and retain the existing catalog and product releases.
