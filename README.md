# Lenovo Watch 9 Revival

Local-first revival of a Lenovo Watch 9 hybrid watch, with no dependency on Lenovo cloud. The owner's watch advertises P1015 and reports firmware 0.2.0.

## MVP
- Discover and identify the watch over BLE.
- Pair locally (physical confirmation if required).
- Read the time indicated by the physical hands from the user; calibrate hands and synchronize local time.
- Verify correct time after disconnect and reconnect; investigate DST/time zone handling.
- No firmware updates, factory reset or unverified GATT writes.

## Reuse-first decision (2026-12-26)
**Reuse existing implementations; do not build a duplicate scanner or Android app.** The primary protocol reference is [TheArqsz/lenovo-watch9-ble](https://github.com/TheArqsz/lenovo-watch9-ble), MIT, pinned to [16ef781](https://github.com/TheArqsz/lenovo-watch9-ble/tree/16ef781be4a1bae0160611c587ae80a6a2494111). Its author reports testing on Windows 11 with P1015 firmware 0.4.0. On macOS we exercised its helpers against the owner's firmware 0.2.0; the interactive CLI was not tested end-to-end. It does not implement observed-hand calibration. A separate local experiment based on Gadgetbridge's AGPL workflow calibrated the hands once; it is not included in this repository. Android/Gadgetbridge remains a fallback, and has not been tested here. Preserve upstream licenses and do not mix the AGPL experiment into a proposed MIT implementation without resolving licensing. See [hardware test notes](docs/hardware-test-2026-12-26.md), [iPhone feasibility](docs/ios-feasibility.md) and [reuse audit](docs/reuse-audit.md).

## Existing work
[Gadgetbridge Lenovo support](https://freeyourgadget.codeberg.page/gadgetbridge_org/gadgets/wearables/lenovo/) documents vendor-free pairing, time calibration/sync, notifications, alarms (limited testing) and step goal. PR #1190 is referenced there. Use Android as the ready-to-use baseline (especially for manual hand calibration). [Historical setup](https://www.tabletowo.pl/lenovo-watch-9-apliakcja-pierwsze-wrazenia/) describes advertising name Watch 9, physical pairing confirmation, and entering the time actually shown by the hands. Check battery type before replacement (CR2032 reported). No date display should be assumed: the Watch 9 is analog and has no screen.

## Implementation plan
See [the phased implementation plan](docs/implementation-plan.md) for estimates, acceptance gates, and next hands-on steps. Community feedback, Issues and PRs are welcome; redact device IDs and private data. Proposed project license: MIT (pending confirmation and upstream compliance).

## Roadmap
1. Compare physical details; check if hands move; discover local name, service UUIDs, firmware and battery if exposed.
2. Keep Gadgetbridge on Android as a fallback; record results if it is tested.
3. Review the existing MIT Python implementation and documented protocol against Gadgetbridge; validate identity and ACKs; no speculative payloads.
4. Run the existing CLI on a compatible local host; adapt only missing features (manual hands calibration, platform compatibility, reliability), with tests. No new standalone scanner unless justified.
5. Home Assistant custom integration: connectable Bluetooth proxy, HA Bluetooth API, reconnect and disconnect, button for sync, form for manual hand calibration, optional battery/firmware entities. Mobile HA dashboard is first iPhone UI.
6. Stretch goal: direct iPhone control with a minimal SwiftUI/CoreBluetooth companion, optionally shared with macOS. Proof of concept via free Xcode Personal Team; paid distribution requires a separate decision. Android native only if Gadgetbridge is insufficient.
7. Optional alarms, vibration/notifications, activity data if verified.

## Architecture
Watch BLE <-> ESPHome Bluetooth proxy (active GATT) <-> Home Assistant custom integration <-> HA mobile UI; alternative direct BLE via macOS/iOS or Android. The owner reports an existing ESPHome proxy, but active GATT capability and available connection slots have not been verified. The integration and iPhone dashboard are not implemented or installed yet. A generic Bluetooth proxy does not implement the watch protocol. Avoid concurrent central connections. Keep calibration local and private. Use an explicit allowlist for the owner unit; redact identifiers from logs. No home credentials or pairing artifacts committed. See [the HA lab plan](docs/home-assistant-lab.md).

## Protocol helper tests

The small C007 framing and reply-validation helpers under `src/watch9_protocol` are adapted from the MIT upstream project; its copyright notice and license are retained alongside them. They are groundwork, not a complete client or Home Assistant integration. Run the tests without hardware:

```sh
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Tests cover captured frames, invalid checksums and ACKs, time fields and timezone handling. They do not prove Home Assistant or ESPHome interoperability.

## Sources
- https://gadgetbridge.org/
- https://freeyourgadget.codeberg.page/gadgetbridge_org/gadgets/wearables/lenovo/
- https://github.com/Freeyourgadget/Gadgetbridge
- https://esphome.io/components/bluetooth_proxy/
- https://contributors.home-assistant.io/core/integrations/bluetooth/
- https://testhub.pl/recenzja-test-lenovo-watch-9/
- https://www.tabletowo.pl/lenovo-watch-9-apliakcja-pierwsze-wrazenia/

Status: macOS BLE connection, firmware/battery reads and internal time sync verified on the owner's P1015 (firmware 0.2.0). After a separate calibration experiment, the owner reported that the hands matched the Mac to the minute. Repeatability and long-term accuracy remain unverified; see [hardware test notes](docs/hardware-test-2026-12-26.md).
