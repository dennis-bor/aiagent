import unittest
from functions.run_python_file import run_python_file

class TestRunPythonFile(unittest.TestCase):
    def test_run_main(self):
        result = run_python_file("calculator", "main.py")
        self.assertIn("Calculator App\nUsage", result)
        print(result)

    def test_run_calc_3_5(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        self.assertIn('"result": 8', result)
        print(result)

    def test_run_calc_tests(self):
        result = run_python_file("calculator", "tests.py")
        self.assertIn("OK", result)
        print(result)

    def test_run_wrong_dir(self):
        result = run_python_file("calculator", "../main.py")
        self.assertEqual(result,
            'Error: Cannot execute "../main.py" as it is outside the permitted working directory')
        print(result)

    def test_run_nonexistent_file(self):
        result = run_python_file("calculator", "nonexistent.py")
        self.assertEqual(result,
            'Error: "nonexistent.py" does not exist or is not a regular file')
        print(result)

    def test_run_wrong_file_type(self):
        result = run_python_file("calculator", "lorem.txt")
        self.assertEqual(result,
            'Error: "lorem.txt" is not a Python file')
        print(result)


if __name__ == "__main__":
    unittest.main()
