# Implementation plan — 2026-12-26

**Session update:** P1015 firmware 0.2.0 was identified on macOS and the owner reported matching hands after one calibration experiment. The 24-hour and repeat-calibration gates remain open. The next requested priority is a Home Assistant laboratory integration and iPhone Companion UI; see [hardware results](hardware-test-2026-12-26.md) and [HA lab plan](home-assistant-lab.md). The estimates and stages below remain planning guidance, not a claim that the later stages are implemented.

## Goals and priority
- P0: revive the actual watch and independently verify analog time, without vendor cloud or new firmware. Reuse existing tools first.
- P1: reusable local protocol client and optional HA integration (only if useful after P0).
- P2: standalone iPhone app as preferred stretch goal; not a mandatory deliverable. Optional native macOS support, alarms and sensor features.
- Effort ranges below are estimates of active work, not delivery commitments; hardware access, battery, BLE variant and compatibility can change them.

| Stage | Existing issue | Estimate | Gate |
|---|---|---|---|
| A: hardware and BLE identification | #1 | 15–30 minutes | Confirm owned watch advertisement and GATT or diagnose battery |
| B: existing software baseline | #2 / #4 | 30–90 minutes active + 24 h observation | Correct physical time persists and can be set again |
| C: reuse and validation | #3 / #4 | 1–3 hours if no new calibration required | Verified command/response fixtures and specific gap list |
| D: Home Assistant laboratory integration | #5 | 1–2 work sessions (roughly 3–8 hours) | Sync via active proxy and iPhone HA UI; isolated test passed |
| E: optional iPhone/macOS prototype | #6 | 2–4 work sessions (roughly 6–16 hours) | Real iPhone connects and corrects time without HA; free signing trial |
| F: optional release and community testing | #6 / follow-up issues | 1–2 work sessions, review-dependent | Instructions, tests, license/attribution, tagged verified release |

## Stage A — first hands-on session
1. Observe second hand for at least 60 seconds; briefly press normal button. If not working, verify actual cell marking and condition; replace only with matching type/polarity if needed. No reset.
2. On iPhone use Nordic Semiconductor nRF Connect (App Store), scan next to watch. Identify model/name, signal and advertised services. Confirm actual GATT service and characteristics if connectable. Candidate based on upstream is P1015/C007, a800 and a801; do not assume before observation. Do not write unverified payloads or DFU commands.
3. Save redacted test notes: device model, firmware if known, battery status if exposed, protocol variant, tool/OS, timestamp of experiment (not a device identifier), outcomes. Keep private info and raw IDs out of GitHub.
4. Gate: if no BLE advertisement after checking battery/normal wake and competing phone connections, stop and diagnose hardware; do not write software prematurely.

## Stage B — restore time without new code
- If an Android device is available, install stable Gadgetbridge from official F-Droid, pair locally and follow confirmation prompts. Enter time actually shown by the hands (HH:MM:SS), let calibration finish, compare with phone.
- If no Android, test carefully reviewed upstream MIT CLI on a local Mac/Windows/Linux with BLE; pin commit 16ef781be4a1bae0160611c587ae80a6a2494111. Isolate in virtual environment, verify selected watch/model/GATT and ACK before claiming results. Author tested Windows; macOS/Linux needs validation. Python CLI currently does not implement full physical-hand correction; if internal clock sync succeeds but hands disagree, use Gadgetbridge or add only a verified calibration workflow.
- Verify seconds/minutes/hours visually, compare with phone immediately, after disconnect/reconnect, after a repeat calibration and the next day. Proposed initial tolerance: within 5 seconds immediately and after 24 hours within 10 seconds (review if movement characteristics justify another tolerance). No continuous BLE needed to function as a watch.
- Gate: if successful, basic revival is complete even without HA or iOS. If not, record observed failure and solve only that gap.

## Stage C — reuse-first protocol client
- Use pinned MIT project as primary reference, keep upstream license and attribution for copied code. Review Gadgetbridge calibration and applicable source-license obligations separately.
- Separate command framing, reply validation, model detection and BLE transport. Use explicit owner device selection and no writes to unknown peripherals. Tests for frame checksums, ACK matching/status, invalid payloads, local time, timezone and hand calibration. Use authentic redacted fixtures; mocks do not prove physical functionality.
- If existing CLI meets all needs, avoid creating a duplicate client. Refactor only for shared HA/macOS transport or missing features.
- Gate: repeatable real device results, tested fixed protocol layer, no speculative firmware commands, documented supported vs untested commands.

## Stage D — HA integration (optional P1)
- Confirm a connectable Bluetooth proxy with free GATT slots, use HA-managed BLE device and connection APIs, test in lab before production. Keep one connection at a time; disconnect promptly.
- UI MVP: sync action, last sync success/failure, optional battery normal/low, firmware and manual input of observed hands when needed. Use existing HA Companion iPhone app to operate it at home. No continuous polling unless demonstrated useful.
- Validate one repeatable sync through a proxy, device out-of-range behavior and reconnect, and no disruption to other Bluetooth devices. Rollback: disable/remove test integration; no firmware changes.
- Gate: approve regular installation after lab test. If proxy fails, compare direct BLE on a local host before considering new infrastructure.

## Stage E — native iPhone/macOS stretch goal (optional P2)
- Use SwiftUI + CoreBluetooth, port verified protocol behavior and test vectors. Foreground-only scan, explicitly select and connect, physical pairing confirmation, sync and optional observed-hand calibration, battery/firmware, disconnect.
- Use Mac + Xcode with free Apple Personal Team for physical iPhone trial. Owner must decide whether to enable Developer Mode; seven-day provisioning applies. No paid program or App Store distribution without separate owner decision.
- Gate: time can be set directly from iPhone without HA or Lenovo cloud; actual hands match after disconnect. If provisioning burden outweighs need, stop at HA or Android/Python. Native macOS can share protocol model and UI where useful.

## Community and release
- Public collaboration desired. Contributions via Issues and pull requests; report firmware/variant, OS and redacted results. Never publish MAC addresses, serial numbers, credentials, personal activity data or home network details.
- Recommend MIT for original project code, subject to owner approval and upstream compatibility; a public repository without license is not automatically open-source. Before merging/copying code, settle license and maintain attribution, especially for Gadgetbridge-derived material. No upstream code currently imported.
- Use branches and PRs for changes; add automated tests for protocol logic when code exists; hardware acceptance remains manual. Version tags only for tested behavior; release notes must list known limitations.
- No factory reset or OTA/firmware writes planned, no public exposing of HA endpoints.
- See README, docs/reuse-audit.md and docs/ios-feasibility.md. Physical test results and outstanding checks are recorded in docs/hardware-test-2026-12-26.md.
