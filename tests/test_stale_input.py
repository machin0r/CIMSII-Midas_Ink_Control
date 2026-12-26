import unittest
from unittest import mock

import midas_comms


class StaleInputTest(unittest.TestCase):
    def test_input_is_cleared_before_writing(self):
        conn = midas_comms.MidasSerial("port", 115200, 1, "N", 8, 1)
        conn.serial = mock.Mock()
        conn.serial_write("S\r")
        self.assertEqual(conn.serial.mock_calls,
                         [mock.call.reset_input_buffer(),
                          mock.call.write(b"S"), mock.call.write(b"\r")])


if __name__ == "__main__":
    unittest.main()
