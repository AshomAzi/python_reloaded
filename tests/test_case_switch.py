import unittest

from conversions.case_switch import to_upper, to_lower, to_upper_nth_time, to_lower_nth_time

class TestCaseSwitchFunction(unittest.TestCase):

    def test_to_lower(self):
        self.assertEqual(to_lower("Today ia a very BRIGHT (low) day"), "Today ia a very bright day")
        self.assertEqual(to_lower("What an amazing day (low)"), "What an amazing day")
        self.assertEqual(to_lower("(low) see you soon"), "(low) see you soon" )

    def test_to_upper(self):
        self.assertEqual(to_upper("Today ia a very bright (up) day"), "Today ia a very BRIGHT day")
        self.assertEqual(to_upper("What an amazing day (up)"), "What an amazing DAY")
        self.assertEqual(to_upper("(up) see you soon"), "(up) see you soon" )

    def test_to_upper_nth_time(self):
        self.assertEqual(to_upper_nth_time("Today ia a very bright (up, 2) day"), "Today ia a VERY BRIGHT day")
        self.assertEqual(to_upper_nth_time("What an amazing day (up, 1)"), "What an amazing DAY")
        self.assertEqual(to_upper_nth_time("(up) see you soon"), "(up) see you soon" )
        self.assertEqual(to_upper_nth_time("Today ia a very bright (up, 10) day"), "Today ia a very bright (up, 10) day")

    def test_to_lower_nth_time(self):
        self.assertEqual(to_lower_nth_time("Today ia a VERY BRIGHT (low, 2) day"), "Today ia a very bright day")
        self.assertEqual(to_lower_nth_time("What an amazing DAY (low, 1)"), "What an amazing day")
        self.assertEqual(to_lower_nth_time("(low) see you soon"), "(low) see you soon" )
        self.assertEqual(to_lower_nth_time("Today ia a very BRIGHT (low, 10) day"), "Today ia a very BRIGHT (low, 10) day")