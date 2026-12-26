import unittest
from unittest import mock

import midas_comms


class ReadBackTest(unittest.TestCase):
    def test_failed_read_back_does_not_hide_a_successful_set(self):
        conn = mock.Mock()
        conn.serial_response.side_effect = [True, midas_comms.MidasError("x")]
        pumps = midas_comms.Pumps(conn)
        with self.assertLogs("midas_comms", "WARNING"):
            self.assertIs(pumps.set_fill_speed("5"), True)
        self.assertEqual(pumps.fill_speed["demand"], "5")

    def test_network_id_is_read_back_from_the_new_address(self):
        for node_id, new_address in ((1, 2), (0, 0)):
            conn = mock.Mock()
            conn.serial_response.side_effect = [True, "2"]
            # Skip __init__ so this does not depend on the connection setup
            midas = midas_comms.Midas.__new__(midas_comms.Midas)
            midas.serialconn = conn
            self.assertIs(midas.set_network_id("2", node_id), True)
            self.assertEqual(conn.serial_write.call_args_list,
                             [mock.call("SNI,2\r", node_id),
                              mock.call("SNI?\r", new_address)])


if __name__ == "__main__":
    unittest.main()
