import unittest
from unittest import mock

import midas_comms


class ConnectionTest(unittest.TestCase):
    def test_sub_objects_share_the_connection(self):
        midas = midas_comms.Midas()
        with mock.patch("midas_comms.serial.Serial"):
            midas.create_serial_connection("port")
        for part in (midas.status, midas.pressures, midas.temperature,
                     midas.pumps, midas.purge):
            self.assertIs(part.serialconn, midas.serialconn)


if __name__ == "__main__":
    unittest.main()
