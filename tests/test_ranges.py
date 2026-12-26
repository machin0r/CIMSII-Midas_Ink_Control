import unittest
from unittest import mock

import midas_comms


class RangeTest(unittest.TestCase):
    def setUp(self):
        self.conn = mock.Mock()
        self.conn.serial_response.return_value = True
        self.temperatures = midas_comms.Temperatures(self.conn)

    def test_limits_are_accepted(self):
        for value in ("0", "35.5", "60"):
            self.assertIs(self.temperatures.set_tank_temperature(value), True)

    def test_out_of_range_is_never_sent(self):
        for value in ("-1", "61", "nan", "hot"):
            with self.assertRaises(ValueError):
                self.temperatures.set_tank_temperature(value)
        self.conn.serial_write.assert_not_called()


if __name__ == "__main__":
    unittest.main()
