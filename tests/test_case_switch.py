import unittest

from conversions.case_switch import to_upper, to_lower

class TestCaseSwitchFunction(unittest.TestCase):

    def test_to_lower(self):
        self.assertEqual(to_lower("Today ia a very BRIGHT (low) day"), "Today ia a very bright day")
        self.assertEqual(to_lower("What an amazing day (low)"), "What an amazing day")
        self.assertEqual(to_lower("(low) see you soon"), "(low) see you soon" )

    def test_to_upper(self):
        self.assertEqual(to_upper("Today ia a very bright (up) day"), "Today ia a very BRIGHT day")
        self.assertEqual(to_upper("What an amazing day (up)"), "What an amazing DAY")
        self.assertEqual(to_upper("(up) see you soon"), "(up) see you soon" )