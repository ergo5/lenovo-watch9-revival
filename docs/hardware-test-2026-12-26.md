# macOS hardware test — 2026-12-26

## Setup and identification

- macOS 27.2.1, Python 3.12.14, Bleak 3.1.0; upstream `TheArqsz/lenovo-watch9-ble` at commit `16ef781be4a1bae0160611c587ae80a6a2494111`, in an isolated environment. The upstream module's scan, request and time-frame helpers were exercised through a short diagnostic harness; the interactive CLI was not run end-to-end.
- After disconnecting the iPhone scanner and waking the watch, a single candidate advertised `Watch 9`, model `P1015` and service `A800`. A separate connection confirmed service `A800` and characteristics `A801`, `A802` and `A803`. `A801` had write, write-without-response, notify and read properties.
- The first scan in the execution sandbox failed with a Bluetooth unavailable error; outside that sandbox CoreBluetooth worked. An initial upstream-filter scan found no candidate; a subsequent broader advertisement scan detected the watch after the owner prepared it. These observations do not establish why the first scan missed it.

## Results

- C007 authorization on A801 succeeded with a sequence-matched, checksum-valid reply and status 0. Firmware read: **0.2.0**. Battery read: type 0, value 1, interpreted by upstream as **sufficient**, not a percentage. Replies passed header, length, checksum, operation and command checks.
- The initial internal time read was `2026-12-26 11:33:17` with offset field `+02:00`; Mac local time was in CET (`+01:00`) and approximately one hour earlier. The owner reported physical hands at **06:16** before sync, with no seconds supplied. This is not a precise simultaneous comparison.
- Set-time was sent at `2026-12-26 10:38:57 +0100`. A sequence-matched, valid status-0 ACK was received; immediate readback was `10:38:57`, offset `+01:00`. After disconnect and reconnect, the valid readback was `10:39:39`, offset `+01:00`.
- After the sync, the owner reported all hands rotating past the correct time and subsequently stopping. The later reported hand position was **05:43** while the Mac read approximately **11:05 CET**; the seconds hand was reported to move normally. The two observations were not simultaneous, but clearly do not match. Hand calibration, visual accuracy, repeated calibration, next-day persistence and DST behavior remain to be verified.
- A separate local AGPL-licensed experiment, adapting Gadgetbridge's calibration flow, entered calibration mode and received a valid status-0 ACK. The owner supplied the frozen hand position **05:52:25**. The device returned valid status-0 ACKs for the position, the subsequent local-time write and exiting calibration mode; a structurally valid time reply was received. After the hands finished moving, the owner reported that they matched the Mac at **11:21**. This confirms agreement to the reported minute, not to the second; next-day accuracy remains unverified. The experiment was kept outside this repository's proposed MIT code.
- After calibration, one 10-second scan did not find a unique watch; a subsequent 25-second scan found it and a reconnect returned a valid internal-time frame of **11:23:00 +01:00**. No simultaneous host-time measurement was recorded during that read.

## Reproduction and follow-up

Use the pinned upstream project and its installation instructions in an isolated Python 3.12+ environment. Close other BLE central connections, identify the owner's watch from its advertisement and confirm its actual service and characteristic before sending commands. macOS uses a peripheral UUID rather than a MAC address. The upstream interactive client auto-selects a single advertisement match and sends authorization on connection; it does not independently verify ownership and GATT identity first. Its setters also do not consistently validate reply status. An ACK alone is not proof of correct physical hands: validate frame length, checksum, sequence and status, read the clock back, reconnect and inspect the hands.

For a fresh local installation, outside this repository:

```sh
git clone https://github.com/TheArqsz/lenovo-watch9-ble.git
cd lenovo-watch9-ble
git checkout --detach 16ef781be4a1bae0160611c587ae80a6a2494111
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

After separately confirming the owner's device and A800/A801, the upstream interactive client can be started as `.venv/bin/python lenovo_watch9.py --address <peripheral-UUID> --variant c007`. It sends authorization and reads a dashboard, including the serial number; keep its output private. Its time-sync menu option sends a write; verify the response and physical result independently. The diagnostic harness used in this session added those validation steps and did not request the serial.

The upstream CLI does not implement observed-hand calibration. Gadgetbridge has a separate calibration workflow; the Android application itself was not tested in this session. Its Watch 9 implementation is AGPL-licensed; assess license obligations before copying it into any differently licensed client. The separate experiment has one owner-observed successful calibration, but repeatability and long-term accuracy remain unverified. No factory reset or firmware update was sent. Do not publish BLE identifiers, serials, unrelated advertisements, or personal activity data.
