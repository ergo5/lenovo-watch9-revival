import unittest
from datetime import datetime, timedelta, timezone

from watch9_protocol.frames import build_request, successful_ack, time_body, valid_reply


class FramesTest(unittest.TestCase):
    def test_upstream_captured_authorization_and_ack(self):
        self.assertEqual(build_request(1, bytes.fromhex('04 01 05 00')), bytes.fromhex('23 01 04 31 01 04 01 05 00 72'))
        ack = bytes.fromhex('23 01 01 13 01 00 40')
        self.assertTrue(successful_ack(ack, 1))
        self.assertFalse(successful_ack(ack, 2))
        self.assertFalse(successful_ack(bytes.fromhex('23 01 01 13 01 01 3f'), 1))
        self.assertFalse(successful_ack(bytes.fromhex('23 01 01 13 01 00 41'), 1))
        self.assertFalse(successful_ack(ack[:-1], 1))

    def test_upstream_captured_battery_reply_and_corruption(self):
        reply = bytes.fromhex('23 01 05 13 01 08 01 14 00 01 76')
        self.assertTrue(valid_reply(reply))
        self.assertFalse(valid_reply(reply[:-1] + b'\x77'))
        self.assertFalse(valid_reply(b'\x23\x01\x04' + reply[3:]))
        self.assertFalse(successful_ack(reply, 1))

    def test_time_body_uses_calendar_time_and_offset(self):
        local = datetime(2026, 12, 26, 10, 38, 57, tzinfo=timezone(timedelta(hours=1)))
        self.assertEqual(time_body(local), bytes.fromhex('01 01 08 26 12 26 10 38 57 01 00 06'))
        india = local.astimezone(timezone(timedelta(hours=5, minutes=30)))
        self.assertEqual(time_body(india)[9:11], bytes([5, 50]))
        newfoundland = local.astimezone(timezone(-timedelta(hours=3, minutes=30)))
        self.assertEqual(time_body(newfoundland)[9:11], bytes([0xFD, 50]))

    def test_naive_datetime_and_bad_requests_are_rejected(self):
        with self.assertRaises(ValueError):
            time_body(datetime(2026, 1, 1))
        with self.assertRaises(ValueError):
            time_body(datetime(2026, 1, 1, tzinfo=timezone(-timedelta(minutes=30))))
        with self.assertRaises(ValueError):
            build_request(0, b'\x01\x01\x08')
        with self.assertRaises(ValueError):
            build_request(1, b'')


if __name__ == '__main__':
    unittest.main()
