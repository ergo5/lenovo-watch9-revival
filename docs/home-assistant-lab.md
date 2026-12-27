# Home Assistant laboratory plan

The owner selected Home Assistant with the existing iPhone Companion app as the next priority and reports having an ESPHome Bluetooth proxy. That report does not yet confirm whether the proxy can initiate GATT connections, has a free connection slot, or can reach the watch. The connected Home Assistant tool exposes only selected home controls and cannot inspect Bluetooth or install integrations. A read-only SSH attempt reached the server but the offered key was not accepted; no configuration was changed.

## Before implementation

1. Establish authorized access and confirm the server's identity. Check Home Assistant Core version, installation type, Bluetooth integration and ESPHome proxy configuration. Do not copy host addresses, credentials or other identifying details into public issues or logs.
2. Confirm that Home Assistant sees the owner's P1015 through a connectable scanner, then validate service A800 and characteristic A801 before any watch command. Use Home Assistant-managed Bluetooth and a connection slot rather than launching a separate scanner. Disconnect promptly and avoid simultaneous connections from another central.
3. Use a disposable or isolated lab instance first. Do not change the production Home Assistant installation before a lab test; record rollback steps.

## Proposed first increment

Provide explicit device selection and a manually triggered local-time sync button. Validate the response sequence, checksum and status, read the clock back, and show success or failure in the Companion app. Battery and firmware status may follow. An ACK alone does not prove that the hands are correct.

Observed-hand calibration requires a separate input-and-confirmation workflow; the successful local experiment follows AGPL-licensed Gadgetbridge code and cannot simply be copied into a proposed MIT implementation. Resolve licensing and verify the protocol before integrating it. No HA integration, dashboard, background automation or production installation exists yet.

## Acceptance

- Confirm connectable proxy and device identity; test out-of-range and occupied-slot errors.
- Demonstrate a single sync through the lab proxy, successful response validation and readback, disconnect and reconnect.
- Check physical hands against a reference immediately and again after 24 hours; test repeat calibration separately.
- Only after the lab test consider deployment to production and exposure in the owner's iPhone dashboard.

References: [Home Assistant Bluetooth integration guidance](https://contributors.home-assistant.io/core/integrations/bluetooth/), [Bluetooth adapters and proxies](https://www.home-assistant.io/integrations/bluetooth/), [issue #5](https://github.com/ergo5/lenovo-watch9-revival/issues/5).
