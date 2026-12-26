import unittest
from unittest import mock

import midas_comms


def alarms(reply):
    conn = mock.Mock()
    conn.serial_response.return_value = reply
    return midas_comms.Status(conn).get_alarms()


class AlarmTest(unittest.TestCase):
    def test_no_alarm(self):
        self.assertEqual(alarms("0"), "None")
        self.assertEqual(alarms("00000000 00000000"), "None")

    def test_single_alarm(self):
        self.assertEqual(alarms("8"), "ink bottle empty")
        self.assertEqual(alarms("00000000 00001000"), "ink bottle empty")

    def test_simultaneous_alarms(self):
        expected = "ink level warning, ink bottle empty"
        self.assertEqual(alarms("12"), expected)
        self.assertEqual(alarms("00000000 00001100"), expected)

    def test_highest_alarm_and_spare_bit(self):
        self.assertEqual(alarms("2048"),
                         "recirc pump running to fast (leak/pump fault)")
        self.assertEqual(alarms("4096"), "unknown alarm (bit 12)")

    def test_unreadable_reply_is_not_reported_as_no_alarm(self):
        with self.assertRaises(ValueError):
            alarms("?,C")


if __name__ == "__main__":
    unittest.main()
