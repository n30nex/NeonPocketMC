<p align="center">
  <img src="branding/neonpocketmc-mark.png" alt="NeonPocketMC pocket mesh logo" width="180">
</p>

<h1 align="center">NeonPocketMC</h1>

<p align="center"><strong>One bright interface for pocket-sized MeshCore radios.</strong></p>

Develop the NeonPocketMC firmware family in [targets/](targets/). For installation, use the [current builds](#current-builds) and their exact published source pins in [catalog.json](catalog.json).

> **Choose by exact hardware and role. There is no universal image. Never cross-flash D1L, RC52, RCC6, Heltec V3, or Heltec V4 firmware.** Attach a suitable LoRa antenna before transmitting.

## Guided Web Flasher

Open **[flasher.canadaverse.org](https://flasher.canadaverse.org/)** in Chrome or Edge to choose exact hardware, transport, role, screen, WebUI, observer, repeater, or Room Server features. It detects the connected device family, verifies every release checksum, flashes without a whole-chip erase, checks the reboot, and guides supported server onboarding before USB is disconnected.

The Pi-hosted interface proxies immutable binaries from their owning GitHub releases; it does not keep a second firmware archive. Native-USB companion images use the standard binary MeshCore companion protocol and are separate from BLE or Wi-Fi images.

## Demo-scene boot

<p align="center">
  <img src="docs/images/demoscene/neonpocket-splash.gif" alt="NeonPocketMC animated demo-scene boot sequence" width="660">
</p>

The TFT builds open with a 3.2-second procedural NeonPocketMC sequence: vector-pocket reveal, mesh nodes, chromatic title glitch, star field, raster beam, specular sweep, staged link status, and a final `MESH READY` lockup. This GIF contains 27 checksum-verified frames captured directly from the RCC6 framebuffer—not a mockup. RC52 companions and TFT Room Servers use the same visual language with role-specific status text.

Capture provenance and checksums are recorded in [`docs/images/demoscene/README.md`](docs/images/demoscene/README.md).

## RCC6 Ultimate companion UI

Ultimate keeps the radio useful without a phone: unread-first Home, complete paged messages, recent-node context, live radio health, device tools, and the one-button composer. These are direct 220×128 framebuffer captures from the connected RCC6 production renderer—not browser mockups.

<table>
  <tr>
    <td align="center"><img src="docs/images/rcc6-ultimate/rcc6-ultimate-home.png" alt="RCC6 Ultimate unread-first Home" width="440"><br><strong>Home</strong></td>
    <td align="center"><img src="docs/images/rcc6-ultimate/rcc6-ultimate-inbox.png" alt="RCC6 Ultimate paged Inbox" width="440"><br><strong>Inbox</strong></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/rcc6-ultimate/rcc6-ultimate-network.png" alt="RCC6 Ultimate Network Explorer" width="440"><br><strong>Network Explorer</strong></td>
    <td align="center"><img src="docs/images/rcc6-ultimate/rcc6-ultimate-radio.png" alt="RCC6 Ultimate Radio analytics" width="440"><br><strong>Radio analytics</strong></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/rcc6-ultimate/rcc6-ultimate-tools.png" alt="RCC6 Ultimate Tools" width="440"><br><strong>Tools</strong></td>
    <td align="center"><img src="docs/images/rcc6-ultimate/rcc6-ultimate-power.png" alt="RCC6 Ultimate Power confirmation" width="440"><br><strong>Power</strong></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/rcc6-ultimate/rcc6-ultimate-composer-targets.png" alt="RCC6 Ultimate one-button target picker" width="440"><br><strong>Target picker</strong></td>
    <td align="center"><img src="docs/images/rcc6-ultimate/rcc6-ultimate-composer-phrases.png" alt="RCC6 Ultimate one-button phrase composer" width="440"><br><strong>Quick composer</strong></td>
  </tr>
</table>

Capture provenance is recorded in [`docs/images/rcc6-ultimate/README.md`](docs/images/rcc6-ultimate/README.md).

## RCC6 classic UI

These are direct, pixel-for-pixel captures of the 220×128 framebuffer running on an RCC6—not mockups. They were captured from a temporary diagnostics build based on the exact [`v1.2.0-rc.1`](https://github.com/n30nex/NeonPocketMC-RCC6/releases/tag/v1.2.0-rc.1) source; the capture hook is not included in public firmware.

<table>
  <tr>
    <td align="center"><img src="docs/images/rcc6-ui/rcc6-home.png" alt="RCC6 NeonPocketMC Home dashboard" width="440"><br><strong>Home</strong></td>
    <td align="center"><img src="docs/images/rcc6-ui/rcc6-nearby.png" alt="RCC6 NeonPocketMC Nearby page" width="440"><br><strong>Nearby</strong></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/rcc6-ui/rcc6-radio.png" alt="RCC6 NeonPocketMC Radio statistics" width="440"><br><strong>Radio statistics</strong></td>
    <td align="center"><img src="docs/images/rcc6-ui/rcc6-advert.png" alt="RCC6 NeonPocketMC Advert action" width="440"><br><strong>Mesh advert</strong></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/rcc6-ui/rcc6-quick-reply.png" alt="RCC6 NeonPocketMC Quick Reply page" width="440"><br><strong>One-button Quick Reply</strong></td>
    <td align="center"><img src="docs/images/rcc6-ui/rcc6-diagnostics.png" alt="RCC6 NeonPocketMC Diagnostics page" width="440"><br><strong>Diagnostics</strong></td>
  </tr>
  <tr>
    <td colspan="2" align="center"><img src="docs/images/rcc6-ui/rcc6-power.png" alt="RCC6 NeonPocketMC Power confirmation" width="440"><br><strong>Power confirmation</strong></td>
  </tr>
</table>

Capture provenance and checksums are recorded in [`docs/images/rcc6-ui/README.md`](docs/images/rcc6-ui/README.md).

## RCC6 Ultimate service dashboards

The Ultimate Observer and full Room Server share a responsive local dashboard for field status, radio health, MQTT visibility, and recently heard mesh activity. These are real browser captures from the released RCC6 server firmware, not design mockups.

<table>
  <tr>
    <td align="center"><img src="docs/images/rcc6-server/observer-overview-live.png" alt="RCC6 Ultimate Observer overview dashboard" width="440"><br><strong>Live overview</strong></td>
    <td align="center"><img src="docs/images/rcc6-server/observer-radio-live.png" alt="RCC6 Ultimate Observer radio metrics" width="440"><br><strong>Radio metrics</strong></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/rcc6-server/observer-mqtt-live.png" alt="RCC6 Ultimate Observer MQTT dashboard" width="440"><br><strong>MQTT status</strong></td>
    <td align="center"><img src="docs/images/rcc6-server/observer-map-live.png" alt="RCC6 Ultimate Observer recently heard mesh map" width="440"><br><strong>Recently heard mesh</strong></td>
  </tr>
</table>

Capture provenance and checksums are recorded in [`docs/images/rcc6-server/README.md`](docs/images/rcc6-server/README.md).

## Live Heltec OLED UI

These frames were captured from the OLED framebuffer running on the physical Heltec V3 qualification unit. The Heltec V4 uses the same compact NeonPocket interaction model with its own board and radio-power implementation.

<p align="center">
  <img src="docs/images/heltec-v3/neonpocket-v3-splash-on-device.gif" alt="NeonPocketMC demo-scene boot captured from the Heltec V3 OLED" width="512">
</p>

<table>
  <tr>
    <td align="center"><img src="docs/images/heltec-v3/neonpocket-v3-home.png" alt="Heltec V3 NeonPocket Home" width="360"><br><strong>Home</strong></td>
    <td align="center"><img src="docs/images/heltec-v3/neonpocket-v3-bluetooth.png" alt="Heltec V3 NeonPocket Bluetooth" width="360"><br><strong>Bluetooth</strong></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/heltec-v3/neonpocket-v3-advert.png" alt="Heltec V3 NeonPocket Advert" width="360"><br><strong>Advert</strong></td>
    <td align="center"><img src="docs/images/heltec-v3/neonpocket-v3-power.png" alt="Heltec V3 NeonPocket Power" width="360"><br><strong>Power</strong></td>
  </tr>
</table>

### Heltec V4/V4.3

<p align="center">
  <img src="docs/images/heltec-v4/neonpocket-v4-splash-on-device.gif" alt="NeonPocketMC demo-scene boot captured from the Heltec V4 OLED" width="512">
</p>

<table>
  <tr>
    <td align="center"><img src="docs/images/heltec-v4/neonpocket-v4-home.png" alt="Heltec V4 NeonPocket Home" width="360"><br><strong>Home</strong></td>
    <td align="center"><img src="docs/images/heltec-v4/neonpocket-v4-nearby.png" alt="Heltec V4 NeonPocket Nearby" width="360"><br><strong>Nearby</strong></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/heltec-v4/neonpocket-v4-radio.png" alt="Heltec V4 NeonPocket Radio" width="360"><br><strong>Radio</strong></td>
    <td align="center"><img src="docs/images/heltec-v4/neonpocket-v4-bluetooth.png" alt="Heltec V4 NeonPocket Bluetooth" width="360"><br><strong>Bluetooth</strong></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/heltec-v4/neonpocket-v4-advert.png" alt="Heltec V4 NeonPocket Advert" width="360"><br><strong>Advert</strong></td>
    <td align="center"><img src="docs/images/heltec-v4/neonpocket-v4-power.png" alt="Heltec V4 NeonPocket Power" width="360"><br><strong>Power</strong></td>
  </tr>
</table>

Capture provenance and checksums are recorded with each device gallery under [`docs/images`](docs/images).

## Heltec V4.2 Solar BLE companion

[Solar BLE RC1](https://github.com/n30nex/NeonPocketMC-Heltec-V4/releases/tag/v1.17.1-v42-solar-ble-rc.1)
is a separate test candidate for the original Heltec V4.2 with a single-cell
LiPo and regulated 5 V solar input. It retains standard MeshCore/MeshMapper
BLE access and continuous LoRa receive, reduces idle overhead, and adds
60-second battery checks after protective low-voltage sleep.

USB startup and a phone connection were checked on one V4.2. Battery-only
reconnection, discharge/recharge recovery and overnight endurance remain under
test; desktop BLE reads have timed out and are being investigated. The board's
approximately 540 mA solar charger and lack of cell-temperature charge control
remain hardware limits. V4 R8 is excluded. Read the
[installation and test guide](https://github.com/n30nex/NeonPocketMC-Heltec-V4/releases/download/v1.17.1-v42-solar-ble-rc.1/START_HERE.md)
before using the [Solar BLE flasher profile](https://flasher.canadaverse.org/?device=heltec-v4&profile=solar-ble-companion).

## ULP Solar Repeaters

[ULP v1.0.0-rc.4](https://github.com/n30nex/NeonPocketMC-ULP-Solar-Repeaters/releases/tag/v1.0.0-rc.4)
includes the corrected [USB configurator](https://github.com/n30nex/NeonPocketMC-ULP-Solar-Repeaters/releases/download/v1.0.0-rc.4/NeonPocketMC-ULP-Configurator.zip)
for Windows, macOS, and Linux. It fixes nRF52 replies and fragmented USB lines.
Existing rc.2/rc.3 users can use it without reflashing or resetting settings.

[NeonPocketMC ULP Solar Repeaters](https://github.com/n30nex/NeonPocketMC-ULP-Solar-Repeaters) are experimental MeshCore 1.17.1 builds for Heltec V3/V4, RAK4631, RAK3401 1 W, Xiao ESP32-S3, Xiao nRF52840, RCC6, and RC52. RCC6 and RC52 each have separate headless and 220×128 TFT images.

Power saving is **ON by default** on new installs. The recommended balanced profile combines MCU sleep with SX1262 receive duty cycling; the simple USB configurator handles name, radio preset, transmit power, admin password, and the ULP level before deployment. This work is based on and fully attributes [IoTThinks' EasySkyMesh power-saving implementation](https://github.com/IoTThinks/EasySkyMesh/releases/tag/PowerSaving17.1).

> RX duty cycling trades receive availability for energy savings and can miss packets. Solar deployments still require a protected battery and an external MPPT/charge controller matched to the panel and cell—never connect a raw panel directly to VBAT or USB.

## Current builds

Each product release is pinned to an exact source commit and artifact checksum in [`catalog.json`](catalog.json). Board-specific bootloaders, partitions, displays, and radio power paths remain separate.

| Hardware | Role | Current release | Normal install |
|---|---|---|---|
| Heltec WiFi LoRa 32 V3 + OLED | BLE, native-USB, Ultimate Web companion, or Ultimate Repeater WebUI | [v2.0.0-rc.2](https://github.com/n30nex/NeonPocketMC-Heltec-V3/releases/tag/v2.0.0-rc.2) | Flash the selected app `.bin` at `0x10000` |
| Heltec WiFi LoRa 32 V4 + OLED | BLE, native-USB, Ultimate Web companion, or Ultimate Repeater WebUI | [v2.0.0-rc.2](https://github.com/n30nex/NeonPocketMC-Heltec-V4/releases/tag/v2.0.0-rc.2) | Flash the selected app `.bin` at `0x10000` |
| Heltec WiFi LoRa 32 V4.2 + OLED | Experimental Solar BLE companion, continuous LoRa receive | [Solar BLE RC1](https://github.com/n30nex/NeonPocketMC-Heltec-V4/releases/tag/v1.17.1-v42-solar-ble-rc.1) | App-only update at `0x10000`; read the test guide |
| RC52-L62 + NV3001B TFT | BLE or native-USB companion with NeonPocket UI | [v1.1.0-rc.4](https://github.com/n30nex/NeonPocketMC-RC52/releases/tag/v1.1.0-rc.4) | Copy the selected `.uf2` to the RC52 bootloader drive |
| RC52-L62 without TFT | Screenless BLE companion; pairing PIN `123456` | [v1.0.0-rc.1](https://github.com/n30nex/NeonPocketMC-RC52-Headless/releases/tag/v1.0.0-rc.1) | Copy the BLE `.uf2` to the RC52 bootloader drive |
| RC52-L62 | Headless low-power repeater | [v1.1.0-rc.2](https://github.com/n30nex/NeonPocketMC-RC52-Repeater/releases/tag/v1.1.0-rc.2) | Copy the repeater `.uf2` to the RC52 bootloader drive |
| RC52-L62 | Headless Room Server | [v1.1.0-rc.2](https://github.com/n30nex/NeonPocketMC-RC52-Repeater/releases/tag/v1.1.0-rc.2) | Copy the headless Room Server `.uf2` |
| RC52-L62 + NV3001B TFT | Room Server with local dashboard | [v1.1.0-rc.2](https://github.com/n30nex/NeonPocketMC-RC52-Repeater/releases/tag/v1.1.0-rc.2) | Copy the TFT Room Server `.uf2` |
| RCC6 + NV3001B TFT | Ultimate BLE, native-USB, or Wi-Fi Web companion | [v2.3.0-rc.7](https://github.com/n30nex/NeonPocketMC-RCC6/releases/tag/v2.3.0-rc.7) | Flash the selected app `.bin` at `0x10000` |
| RCC6 without TFT | Screenless BLE, native-USB, or Wi-Fi Web/TCP companion | [v1.0.0-rc.5](https://github.com/n30nex/NeonPocketMC-RCC6-Headless/releases/tag/v1.0.0-rc.5) | Flash the selected app `.bin` at `0x10000` |
| RCC6 | Ultimate MQTT observer/repeater with setup WebUI | [v1.3.0-rc.3](https://github.com/n30nex/NeonPocketMC-RCC6-Repeater/releases/tag/v1.3.0-rc.3) | Flash the observer app at `0x10000`, then run the configurator |
| RCC6, TFT optional | Ultimate minimal or full Room Server | [v1.3.0-rc.3](https://github.com/n30nex/NeonPocketMC-RCC6-Repeater/releases/tag/v1.3.0-rc.3) | Pick minimal/full and headless/TFT, then flash its app at `0x10000` |
| V3, V4, RAK4631, RAK3401 1 W, Xiao ESP32-S3/nRF52840, RCC6, RC52 | Experimental ULP Solar Repeater; RCC6/RC52 headless or TFT | [v1.0.0-rc.4](https://github.com/n30nex/NeonPocketMC-ULP-Solar-Repeaters/releases/tag/v1.0.0-rc.4) | Pick the exact board image; use app-only `.bin` at `0x10000` or matching nRF52 `.uf2` |
| SenseCAP Indicator D1L | DeskOS touch companion with repeater and room management | [v1.7.9](https://github.com/n30nex/DeskOS-MeshCore/releases/tag/v1.7.9) | Existing DeskOS: app at `0x20000`; fresh install: full 8 MB image at `0x0` |

The RCC6 Web companion and networked service builds now use human-first dashboards with traffic bars, delivery and signal analytics, nearby-radio freshness, and coordinate-backed maps that never invent node locations. The MQTT observer/repeater defaults to **3-byte packet hash mode**. Its Windows/Linux configurator covers node name, radio preset and custom radio values, Wi-Fi, MQTT broker selection, and post-setup IP discovery. The preferred public brokers are `mqtt1.meshcore.ca` and `mqtt2.meshcore.ca`; the other upstream-compatible brokers remain selectable/configurable.

For V3, V4, and RCC6 companion Web builds, the LAN WebUI login is `meshcore` plus the eight-letter device key shown before restart. That key is not the home Wi-Fi password.

## Download the suite

Use the newest [NeonPocketMC suite release](https://github.com/n30nex/NeonPocketMC/releases) as the index. It carries the machine-readable catalog and checksum for the catalog; the product repositories above remain the single owners of their firmware binaries and setup packages.

Exact install filenames, sizes, SHA-256 values, release links, and source commits for every installable file are recorded in [`catalog.json`](catalog.json).

## Source layout

A plain clone contains ten editable PlatformIO projects in [targets/](targets/), one per product ID. Choose the directory for your hardware and role. The [target guide](targets/README.md) lists the source revisions, test commands and release boundaries.

The `firmware/` submodules below preserve the exact published snapshots, including DeskOS. They can be older than the development projects. Initialize these only when you need to inspect release source.

```text
firmware/
  heltec-v3-companion/
  heltec-v4-companion/
  heltec-v42-solar-companion/
  rc52-companion/
  rc52-headless-companion/
  rc52-repeater/
  rcc6-companion/
  rcc6-headless-companion/
  rcc6-mqtt-repeater/
  ulp-solar-repeaters/
  deskos-meshcore/
```

To inspect all published snapshots, run the following from the suite root after a plain clone.

```bash
git submodule update --init --recursive
git submodule update --init --checkout -- firmware/rcc6-mqtt-repeater
```

Recursive clones skip the RCC6 MQTT repeater snapshot because that historical commit contains a nested `.meshlog-review` Git link with no URL. The second command fetches the exact pinned commit without following that link. For development, use [targets/rcc6-server](targets/rcc6-server/).

## Important hardware notes

- **RC52:** use the UF2 bootloader path for normal installs. Do not replace the SoftDevice or bootloader. The dedicated screenless BLE build uses fixed pairing PIN `123456`.
- **Heltec V3/V4:** use the matching app image at `0x10000` for normal updates. Do not erase the whole flash; full-chip backups can contain private MeshCore identity material.
- **RCC6:** use the app image at `0x10000` for normal updates. Use a merged recovery image at `0x0` only when bootloader/partition recovery is required. Do not erase the whole flash.
- **SenseCAP Indicator D1L:** use the DeskOS update image at `0x20000` on an existing install. The full 8 MB image at `0x0` is destructive and only for a fresh or unrecoverable device. The RP2040 SD bridge uses a separate UF2/BOOTSEL step; neither path formats the SD card.
- RCC6 merged recovery images stop well before SPIFFS and preserve MeshCore identity, contacts, channels, and preferences; they reset NVS-backed BLE bonds and saved Wi-Fi.
- The RC52 and RCC6 boards do **not** contain an MPPT controller suitable for an unregulated solar panel. Outdoor solar installs need an external regulator/charger matched to the panel and protected 1-cell battery.
- ULP Solar Repeaters are community builds based on IoTThinks EasySkyMesh power-saving work; they are not official IoTThinks, Heltec, RAKwireless, Seeed Studio, or MeshCore firmware.

See [`FLASHING.md`](FLASHING.md) for practical install and recovery instructions.

Room Server profiles, animated companion startup, RCC6 Diagnostics, and one-button Quick Reply are now shipped as prerelease candidates. Remaining improvements are tracked in [`docs/STACK_ROADMAP.md`](docs/STACK_ROADMAP.md).

## Verification

Run [`python scripts/verify_targets.py`](scripts/verify_targets.py) to check the development projects and [`python scripts/verify_catalog.py`](scripts/verify_catalog.py) to check the release pins and catalog metadata. The [release rehearsal](docs/RELEASES.md) builds unsigned candidates from this repository. Public downloads and RCC6 production signing remain in their original repositories.

Root documentation and catalog code are MIT licensed. The target directories and release submodules retain their own upstream and third-party licenses.
