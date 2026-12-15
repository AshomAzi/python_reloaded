import unittest

from helper import helper

class TestHelperFunction(unittest.TestCase):

    def test_helper(self):
        self.assertEqual(helper("I got 1A (hex) points in the exam"), "I got 26 points in the exam")