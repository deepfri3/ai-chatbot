
from functions.get_files_info import get_files_info
import unittest

class TestGetFilesInfo(unittest.TestCase):

    def test_1_cwd_in_wd_path(self):
        print("Result for current directory:")
        result = get_files_info("calculator", ".")
        print(result)
        self.assertIn("Success", result)
    def test_2_dir_not_exist(self):
        print("Result for 'pkg' directory:")
        result = get_files_info("calculator", "pkg")
        print(result)
        self.assertIn("Success", result)
    def test_3_par_dir_not_in_path(self):
        print("Result for '/bin' directory:")
        result = get_files_info("calculator", "/bin")
        print(result)
        self.assertIn("Error", result)
    def test_4_dir_is_not_dir(self):
        print("Result for '../' directory:")
        result = get_files_info("calculator", "../")
        print(result)
        self.assertIn("Error", result)

if __name__ == "__main__":
    unittest.main()
