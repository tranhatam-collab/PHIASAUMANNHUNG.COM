"""Machine E2E gate wrapper — keeps release HTTP probes hermetic and local."""

import socket
import unittest

from scripts.e2e_local import main


def free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


class LocalE2ETests(unittest.TestCase):
    def test_e2e_local_passes_against_fresh_dist(self):
        self.assertEqual(main(["--port", str(free_port())]), 0)


if __name__ == "__main__":
    unittest.main()
