import unittest

from greeting import greet


class GreetingTests(unittest.TestCase):
    def test_named(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_empty(self):
        self.assertEqual(greet(""), "Hello, world!")

    def test_whitespace(self):
        self.assertEqual(greet("   "), "Hello, world!")
