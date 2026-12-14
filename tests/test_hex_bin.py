import unittest

from conversions.hex_bin import hex_dec, bin_dec

class TestHexAndBinaryConversions(unittest.TestCase):

    def test_hex_dec(self):
        self.assertEqual(hex_dec("I got 1A (hex) points in the exam"), "I got 26 points in the exam")
        self.assertEqual(hex_dec("The color code is FF (hex)"), "The color code is 255")
        self.assertEqual(hex_dec("ff (hex) people were found here"), "255 people were found here")
        self.assertEqual(hex_dec("I am number 1a (hex)"), "I am number 26")
        self.assertEqual(hex_dec("(hex) and 2B (hex) points"), "(hex) and 43 points")

    def test_bin_dec(self):
        self.assertEqual(bin_dec("I got 1101 (bin) points in the exam"), "I got 13 points in the exam")
        self.assertEqual(bin_dec("The binary code is 1010 (bin)"), "The binary code is 10")
        self.assertEqual(bin_dec("1111 (bin) people were found here"), "15 people were found here")
        self.assertEqual(bin_dec("I am number 1001 (bin)"), "I am number 9")
        self.assertEqual(bin_dec("(bin) and 1010 (bin) points"), "(bin) and 10 points")