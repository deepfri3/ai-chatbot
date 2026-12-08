
from functions.get_file_contents import get_file_content
import unittest

class TestGetFilesInfo(unittest.TestCase):

    def test_1_file_exceeds_max_chars(self):
        result = get_file_content("calculator", "lorem.txt")
        print(f"lorem.txt length: {len(result)}")
        print(f"lorem.txt truncated: {'truncated' in result}")
        self.assertGreater(len(result), 0)
        self.assertIn("truncated", result)
    def test_2_file_exists(self):
        result = get_file_content("calculator", "main.py")
        print(result)
        self.assertGreater(len(result), 0)
        self.assertNotIn("truncated", result)
    def test_3_subdir_file_exists(self):
        result = get_file_content("calculator", "pkg/calculator.py")
        print(result)
        self.assertGreater(len(result), 0)
        self.assertNotIn("truncated", result)
    def test_4_not_a_file_error(self):
        result = get_file_content("calculator", "/bin/cat")
        print(result)
        self.assertIn("Error", result)
    def test_5_file_does_not_exist(self):
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        print(result)
        self.assertIn("Error", result)

if __name__ == "__main__":
    unittest.main()
