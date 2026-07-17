import unittest

import whitebox_control


class PackageTest(unittest.TestCase):
    def test_version_is_exposed(self) -> None:
        self.assertEqual(whitebox_control.__version__, "0.1.0")


if __name__ == "__main__":
    unittest.main()
