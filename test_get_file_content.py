import unittest
from functions.get_file_content import get_file_content

class TestGetFileContent(unittest.TestCase):
    def test_get_lorem(self):
        result = get_file_content("calculator", "lorem.txt")
        self.assertTrue(len(result) == 10051)
        self.assertTrue(result.endswith("[...File 'lorem.txt' truncated at 10000 characters]"))

    def test_get_main(self):
        result = get_file_content("calculator", "main.py")
        self.assertTrue("def main():" in result)
        print(result)

    def test_get_pkg_calc(self):
        result = get_file_content("calculator", "pkg/calculator.py")
        self.assertTrue("class Calculator:" in result)
        print(result)

    def test_get_bin_cat(self):
        result = get_file_content("calculator", "/bin/cat")
        self.assertEqual(result,
            "Error: Cannot read '/bin/cat' as it is outside the permitted working directory"
        )
        print(result)

    def test_get_nonexistent(self):
        result = get_file_content("calculator", "pkg/does_not_exist.txt")
        self.assertEqual(result,
            "Error: File not found or is not a regular file: 'pkg/does_not_exist.txt'"
        )
        print(result)


if __name__ == "__main__":
    unittest.main()
