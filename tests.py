# tests.py

import unittest
# from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file


class TestGetFilesInfo(unittest.TestCase):

    # def setUp(self):
        # self.get_files_info = get_files_info

    # def test_get_calculator(self):
    #     result = get_files_info("calculator", ".")
    #     print(f"Result for current directory: \n{result}")

    # def test_get_pkg(self):
    #     result = get_files_info("calculator", "pkg")
    #     print(f"Result for 'pkg' directory: \n{result}")

    # def test_calculator_bin(self):
    #     result = get_files_info("calculator", "./bin")
    #     print(f"Result for '/bin' directory: \n{result}")

    # def test_calculator_bin(self):
    #     result = get_files_info("calculator", "../")
    #     print(f"Result for '../' directory: \n{result}")

    # def test_get_calculator(self):
    #     result = get_file_content("calculator", "lorem.txt")
    #     print(f"Result for current directory: \n{result}")

    # def test_get_main(self):
    #     result = get_file_content("calculator", "main.py")
    #     print(f"Result for current directory: \n{result}")

    # def test_get_calculator(self):
    #     result = get_file_content("calculator", "pkg/calculator.py")
    #     print(f"Result for current directory: \n{result}")

    # def test_get_bin(self):
    #     result = get_file_content("calculator", "/bin/cat")
    #     print(f"Result for current directory: \n{result}")

    # def test_get_not_exist(self):
    #     result = get_file_content("calculator", "pkg/does_not_exist.py")
    #     print(f"Result for current directory: \n{result}")

    def test_write_1(self):
        result = run_python_file("calculator", "main.py")
        print(f"Result 1: \n{result}")

    def test_write_2(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(f"Result 2: \n{result}")

    def test_write_3(self):
        result = run_python_file("calculator", "tests.py")
        print(f"Result 3: \n{result}")

    def test_write_4(self):
        result = run_python_file("calculator", "../main.py")
        print(f"Result 2: \n{result}")

    def test_write_5(self):
        result = run_python_file("calculator", "nonexistent.py")
        print(f"Result 3: \n{result}")


if __name__ == "__main__":
    unittest.main()