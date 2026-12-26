import unittest

import serial

import midas_comms


class FakeSerial(serial.SerialBase):
    """Replays canned bytes through pyserial's own read_until"""
    is_open = True

    def __init__(self, data):
        super().__init__()
        self.data = data

    def read(self, size=1):
        chunk, self.data = self.data[:size], self.data[size:]
        return chunk


def reply(data, response_type):
    conn = midas_comms.MidasSerial("port", 115200, 1, "N", 8, 1)
    conn.serial = FakeSerial(data)
    return conn.serial_response(response_type)


class ReplyTest(unittest.TestCase):
    def test_get_returns_the_value(self):
        self.assertEqual(reply(b"A,250,\r", "get"), "250")
        self.assertEqual(reply(b"A,250\r", "get"), "250")

    def test_get_stops_at_the_carriage_return(self):
        self.assertEqual(reply(b"A,1C2,\rA,9,\r", "get"), "1C2")

    def test_set_acknowledged(self):
        self.assertIs(reply(b",A,\r", "set"), True)
        self.assertIs(reply(b",N,\r", "set"), False)

    def test_rejected_command_raises(self):
        for data in (b"?,\r", b">,\r"):
            with self.assertRaises(midas_comms.MidasError):
                reply(data, "set")

    def test_timeout_raises(self):
        for data in (b"", b"A,25"):
            with self.assertRaises(midas_comms.MidasError):
                reply(data, "get")

    def test_garbled_reply_raises(self):
        with self.assertRaises(midas_comms.MidasError):
            reply(b"A,\xff,\r", "get")

    def test_write_to_closed_port_raises(self):
        conn = midas_comms.MidasSerial("port", 115200, 1, "N", 8, 1)
        conn.serial = serial.Serial()
        with self.assertRaises(serial.SerialException):
            conn.serial_write("STA?\r")


if __name__ == "__main__":
    unittest.main()
