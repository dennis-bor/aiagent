import unittest
from functions.get_files_info import get_files_info

class TestGetFileInfo(unittest.TestCase):
    def test_calculator_dir(self):
        result = get_files_info("calculator", ".")
        self.assertEqual(result,
            "Result for current directory:"
            "\n  - pkg: file_size=44 bytes, is_dir=True"
            "\n  - tests.py: file_size=1401 bytes, is_dir=False"
            "\n  - main.py: file_size=768 bytes, is_dir=False"
        )
        print(result)

    def test_calculator_pkg_dir(self):
        result = get_files_info("calculator", "pkg")
        self.assertEqual(result,
            "Result for 'pkg' directory:"
            "\n  - render.py: file_size=418 bytes, is_dir=False"
            "\n  - calculator.py: file_size=1812 bytes, is_dir=False"
        )
        print(result)

    def test_calculator_bin_dir(self):
        result = get_files_info("calculator", "/bin")
        self.assertEqual(result,
            "Result for '/bin' directory:"
            "\n    Error: Cannot list '/bin' as it is outside the permitted working directory"
        )
        print(result)

    def test_calculator_empty_dir(self):
        result = get_files_info("calculator", "../")
        self.assertEqual(result,
            "Result for '../' directory:"
            "\n    Error: Cannot list '../' as it is outside the permitted working directory"
        )
        print(result)

if __name__ == "__main__":
    unittest.main()