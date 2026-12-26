# Optional native iPhone support — decision 2026-12-26

Owner preference: a direct iPhone companion would be the ideal outcome, not a condition for revival or for MVP acceptance. Continue reuse-first; working offline time and physical-hand calibration are the actual MVP. No paid developer membership, App Store publishing or security-setting changes authorized at this stage.

## Feasibility
The Watch 9 uses BLE GATT. Apple's CoreBluetooth supports the central role for discovery, connection, characteristic writes and notifications. Use SwiftUI for a minimal shared iOS/macOS app and a separate protocol/session layer. The MIT Python project already maps the C007 commands and provides frame test vectors; use them as a reference and retain license/copyright for any copied code. Its internal time setter is not equivalent to explicit physical-hand calibration; verify the latter via tested Gadgetbridge behavior and applicable license. Android remains Gadgetbridge rather than building a duplicate.

### Minimal standalone app (optional, after hardware validation)
- Scan and explicitly select owned Watch 9; verify model/service/characteristic, not name alone (Apple peripheral identifiers are UUIDs, not MAC addresses).
- Connect in foreground, subscribe to notifications, confirm pairing physically where required.
- Read firmware and battery (normal/low rather than inventing a percentage).
- Sync actual local time, check acknowledgement and readback, verify hands visually.
- Optional manual HH:MM:SS observed hands calibration, verified against physical watch, release BLE session promptly.
- Keep data local: Bluetooth permission explanation NSBluetoothAlwaysUsageDescription; no accounts, cloud, background polling, firmware updates, factory reset, or unverified writes.
- Foreground use deliberately avoids background-execution complexities. Test on a real iPhone, not just simulator; Mac Xcode target may reuse UI and protocol layer. Optional alarms / steps only after tested.

## Delivery alternatives
1. Existing Home Assistant Companion app with dashboard and active BLE proxy: no custom Apple signing and no incremental Apple fee. Uses already existing local infrastructure, but watch must be within proxy range even if iPhone is remote. HA integration still needs implementation/validation.
2. Free Xcode Personal Team: Mac, Xcode, Apple Account; connect physical iPhone, sign personal development build, enable Developer Mode if user approves (reduces device security). No App Store review or paid membership. Apple provisioning expires after seven days; rebuild/reinstall periodically (limits: 10 app IDs, 3 devices, 3 apps/device). Great for proof of concept, not ideal for continuous installation.
3. Paid Apple Developer Program: US $99/year nominal, local pricing varies; TestFlight builds expire after 90 days and may require review for external testers. App Store distribution requires Apple's review; it is optional and not yet approved. Paid membership not necessary for initial local testing.
4. Safari / generic web UI: HA-backed web dashboard is feasible; do not assume normal Safari/PWA gives direct BLE access. Native CoreBluetooth is preferred for standalone mode. Generic BLE utilities are useful for diagnosis but not a ready consumer watch app.

## Decision gates
- Verify hardware with existing Android Gadgetbridge or existing MIT CLI first; do not port before validating sync and actual hand alignment.
- If only occasional calibration is needed, stop once the watch is functional or use HA dashboard.
- If direct iPhone control outside home is valuable, build the small SwiftUI/CoreBluetooth prototype using free signing, then decide whether signing overhead warrants any paid distribution.
- No native app has been written, signed, installed or tested as of this document. HA integration remains pending.

## Official Apple references
https://developer.apple.com/documentation/corebluetooth
https://developer.apple.com/documentation/bundleresources/information-property-list/nsbluetoothalwaysusagedescription
https://developer.apple.com/help/account/basics/about-your-developer-account/
https://developer.apple.com/help/account/membership/program-enrollment/
https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device
https://developer.apple.com/programs/enroll/
https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview/
