
from functions.write_file import write_file
import unittest

class TestGetFilesInfo(unittest.TestCase):

    def test_1_write_success(self):
        text = "wait, this isn't lorem ipsum"
        result = write_file("calculator", "lorem.txt", text)
        print(result)
        self.assertIn("Successfully", result)
        self.assertIn(str(len(text)), result)
    def test_2_write_new_file(self):
        text = "lorem ipsum dolor sit amet"
        result = write_file("calculator", "pkg/morelorem.txt", text)
        print(result)
        self.assertIn("Successfully", result)
        self.assertIn(str(len(text)), result)
    def test_3_work_dir_err(self):
        text = "this should not be allowed"
        result = write_file("calculator", "/tmp/temp.txt", text)
        print(result)
        self.assertIn("Error:", result)

if __name__ == "__main__":
    unittest.main()
