import unittest
from hello import greet


class TestGreet(unittest.TestCase):
    def test_greet_world(self):
        """greet("World") が正しいメッセージを返すか確認する。"""
        self.assertEqual(greet("World"), "Hello, World!")

    def test_greet_name(self):
        """任意の名前に対して挨拶メッセージを返すか確認する。"""
        self.assertEqual(greet("Ryu"), "Hello, Ryu!")

    def test_greet_empty(self):
        """空文字列を渡した場合も動作するか確認する。"""
        self.assertEqual(greet(""), "Hello, !")


if __name__ == "__main__":
    unittest.main()
