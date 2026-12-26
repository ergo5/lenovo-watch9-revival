# Lenovo Watch 9 Revival

Local-first revival of an apparently discontinued hybrid watch. Owner has confirmed Lenovo Watch 9 by sight; BLE model/firmware still unverified. No dependency on Lenovo cloud.

## MVP
- Discover and identify the watch over BLE.
- Pair locally (physical confirmation if required).
- Read the time indicated by the physical hands from the user; calibrate hands and synchronize local time.
- Verify correct time after disconnect and reconnect; investigate DST/time zone handling.
- No firmware updates, factory reset or unverified GATT writes.

## Reuse-first decision (2026-12-26)
**Do not recreate the BLE protocol or build an Android app from scratch.** Primary candidate: [TheArqsz/lenovo-watch9-ble](https://github.com/TheArqsz/lenovo-watch9-ble), MIT, pinned for review to [16ef781](https://github.com/TheArqsz/lenovo-watch9-ble/tree/16ef781be4a1bae0160611c587ae80a6a2494111). The author reports working connection, battery and set-time commands on P1015 (C007), firmware 0.4.0, Windows 11. Python/Bleak code exists; macOS/Linux are not reported as tested. Gadgetbridge covers manual physical-hand calibration, whereas the Python CLI only sets the internal clock and lacks the explicit hand calibration workflow. Test both before adding anything. Prefer the MIT implementation for HA, with attribution/license retained; audit Gadgetbridge's applicable license before reuse of its code. Owner explicitly prefers direct iPhone control as an ideal optional outcome, not an MVP blocker. Keep HA/iOS development conditional on successful existing-tool validation. See [iPhone feasibility and distribution](docs/ios-feasibility.md). [Detailed reuse audit](docs/reuse-audit.md).

## Existing work
[Gadgetbridge Lenovo support](https://freeyourgadget.codeberg.page/gadgetbridge_org/gadgets/wearables/lenovo/) documents vendor-free pairing, time calibration/sync, notifications, alarms (limited testing) and step goal. PR #1190 is referenced there. Use Android as the ready-to-use baseline (especially for manual hand calibration). [Historical setup](https://www.tabletowo.pl/lenovo-watch-9-apliakcja-pierwsze-wrazenia/) describes advertising name Watch 9, physical pairing confirmation, and entering the time actually shown by the hands. Check battery type before replacement (CR2032 reported). No date display should be assumed: the Watch 9 is analog and has no screen.

## Implementation plan
See [the phased implementation plan](docs/implementation-plan.md) for estimates, acceptance gates, and next hands-on steps. Community feedback, Issues and PRs are welcome; redact device IDs and private data. Proposed project license: MIT (pending confirmation and upstream compliance).

## Roadmap
1. Compare physical details; check if hands move; discover local name, service UUIDs, firmware and battery if exposed.
2. Test current Gadgetbridge on Android; record pairing and calibration results.
3. Review the existing MIT Python implementation and documented protocol against Gadgetbridge; validate identity and ACKs; no speculative payloads.
4. Run the existing CLI on a compatible local host; adapt only missing features (manual hands calibration, platform compatibility, reliability), with tests. No new standalone scanner unless justified.
5. Home Assistant custom integration: connectable Bluetooth proxy, HA Bluetooth API, reconnect and disconnect, button for sync, form for manual hand calibration, optional battery/firmware entities. Mobile HA dashboard is first iPhone UI.
6. Stretch goal: direct iPhone control with a minimal SwiftUI/CoreBluetooth companion, optionally shared with macOS. Proof of concept via free Xcode Personal Team; paid distribution requires a separate decision. Android native only if Gadgetbridge is insufficient.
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

Status: reuse audit complete; no physical BLE test yet. No upstream code copied so far. Implementation/license decision pending device validation.
