# Lenovo Watch 9 Revival

Local-first revival of an apparently discontinued hybrid watch. Owner's unit is visually a strong match for Lenovo Watch 9 (2018), not yet confirmed via BLE. No dependency on Lenovo cloud.

## MVP
- Discover and identify the watch over BLE.
- Pair locally (physical confirmation if required).
- Read the time indicated by the physical hands from the user; calibrate hands and synchronize local time.
- Verify correct time after disconnect and reconnect; investigate DST/time zone handling.
- No firmware updates, factory reset or unverified GATT writes.

## Existing work
[Gadgetbridge Lenovo support](https://freeyourgadget.codeberg.page/gadgetbridge_org/gadgets/wearables/lenovo/) documents vendor-free pairing, time calibration/sync, notifications, alarms (limited testing) and step goal. PR #1190 is referenced there. Use Android as baseline before porting. [Historical setup](https://www.tabletowo.pl/lenovo-watch-9-apliakcja-pierwsze-wrazenia/) describes advertising name Watch 9, physical pairing confirmation, and entering the time actually shown by the hands. Check battery type before replacement (CR2032 reported). No date display should be assumed: the Watch 9 is analog and has no screen.

## Roadmap
1. Compare physical details; check if hands move; discover local name, service UUIDs, firmware and battery if exposed.
2. Test current Gadgetbridge on Android; record pairing and calibration results.
3. Inspect upstream implementation and its license; document frame formats, UUIDs, notifications, ordering and confirmations, with fixed test vectors. No speculative payloads.
4. Implement a Python/Bleak read-only scanner and GATT inspector on macOS/Linux, then verified commands, CLI calibration and tests.
5. Home Assistant custom integration: connectable Bluetooth proxy, HA Bluetooth API, reconnect and disconnect, button for sync, form for manual hand calibration, optional battery/firmware entities. Mobile HA dashboard is first iPhone UI.
6. Optional native SwiftUI/CoreBluetooth app for macOS and iOS, Android native only if Gadgetbridge is insufficient.
7. Optional alarms, vibration/notifications, activity data if verified.

## Architecture
Watch BLE <-> ESPHome Bluetooth proxy (active GATT) <-> Home Assistant custom integration <-> HA mobile UI; alternative direct BLE via macOS/iOS or Android. A generic Bluetooth proxy does not implement the watch protocol. Avoid concurrent central connections. Keep calibration local and private. Use an explicit allowlist for the owner unit; redact identifiers from logs. No home credentials or pairing artifacts committed.

## Sources
- https://gadgetbridge.org/
- https://freeyourgadget.codeberg.page/gadgetbridge_org/gadgets/wearables/lenovo/
- https://github.com/Freeyourgadget/Gadgetbridge
- https://esphome.io/components/bluetooth_proxy/
- https://developers.home-assistant.io/docs/core/bluetooth/
- https://testhub.pl/recenzja-test-lenovo-watch-9/
- https://www.tabletowo.pl/lenovo-watch-9-apliakcja-pierwsze-wrazenia/

Status: research only; no physical BLE test yet. License decision pending upstream audit and owner approval.
