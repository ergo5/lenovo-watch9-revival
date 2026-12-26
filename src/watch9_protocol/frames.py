"""C007 frame helpers, adapted from TheArqsz/lenovo-watch9-ble (MIT).

Upstream: commit 16ef781be4a1bae0160611c587ae80a6a2494111.
See UPSTREAM-LICENSE for the upstream license and copyright notice.
"""
from __future__ import annotations

from datetime import datetime


def _bcd(value: int) -> int:
    if not 0 <= value <= 99:
        raise ValueError("BCD value must be in the range 0..99")
    return (value // 10 << 4) | value % 10


def build_request(sequence: int, body: bytes) -> bytes:
    """Build a C007 request with a nonzero sequence and a valid checksum."""
    if not 1 <= sequence <= 255 or len(body) < 3 or len(body) > 252:
        raise ValueError("Invalid sequence or request body")
    frame = bytearray((0x23, 0x01, len(body), 0x31, sequence))
    frame.extend(body)
    frame.append(sum(byte ^ index for index, byte in enumerate(frame)) & 0xFF)
    return bytes(frame)


def valid_reply(frame: bytes) -> bool:
    """Validate frame envelope and checksum before examining its payload."""
    return (
        len(frame) >= 7
        and frame[:2] == b"\x23\x01"
        and frame[2] == len(frame) - 6
        and frame[3] == 0x13
        and frame[-1] == (sum(byte ^ index for index, byte in enumerate(frame[:-1])) & 0xFF)
    )


def successful_ack(frame: bytes, sequence: int) -> bool:
    """Accept only a validated short ACK for the requested sequence and status 0."""
    return (
        1 <= sequence <= 255 and len(frame) == 7 and valid_reply(frame)
        and frame[4] == sequence and frame[5] == 0
    )


def time_body(now: datetime) -> bytes:
    """Build a time-set body from an aware datetime in its local timezone."""
    offset = now.utcoffset()
    if offset is None or offset.total_seconds() % 60:
        raise ValueError("A timezone-aware datetime with a whole-minute offset is required")
    if not 2000 <= now.year <= 2099:
        raise ValueError("Year must be between 2000 and 2099")
    offset_minutes = int(offset.total_seconds() // 60)
    if abs(offset_minutes) > 14 * 60:
        raise ValueError("Timezone offset is outside the supported range")
    if -60 < offset_minutes < 0:
        raise ValueError("Negative offsets below one hour cannot be encoded unambiguously")
    # Truncate towards zero, matching the documented Java implementation.
    whole_hours = (abs(offset_minutes) // 60) * (-1 if offset_minutes < 0 else 1)
    fraction = round((abs(offset_minutes) % 60) * 100 / 60)
    return bytes((
        0x01, 0x01, 0x08, _bcd(now.year % 100), _bcd(now.month),
        _bcd(now.day), _bcd(now.hour), _bcd(now.minute), _bcd(now.second),
        whole_hours & 0xFF, fraction, now.isoweekday() % 7,
    ))
