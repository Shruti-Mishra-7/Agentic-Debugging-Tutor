from src.error_parser import parse_error


def test_python_traceback():

    error = '''Traceback (most recent call last):
  File "src/main.py", line 5, in <module>
    import cv2
ModuleNotFoundError: No module named 'cv2'
'''

    result = parse_error(error)

    assert result["error_type"] == "ModuleNotFoundError"
    assert result["message"] == "No module named 'cv2'"
    assert result["file"] == "src/main.py"
    assert result["line_number"] == 5


def test_single_line_error():

    result = parse_error("NameError: name 'x' is not defined")

    assert result["error_type"] == "NameError"
    assert result["message"] == "name 'x' is not defined"
    assert result["file"] is None
    assert result["line_number"] is None


def test_multiple_traceback_frames():

    error = '''Traceback (most recent call last):
  File "main.py", line 10
  File "loader.py", line 25
ValueError: Invalid input
'''

    result = parse_error(error)

    assert result["file"] == "loader.py"
    assert result["line_number"] == 25


def test_unknown_error():

    error = "npm ERR! Missing script"

    result = parse_error(error)

    assert result["error_type"] is None
    assert result["message"] == error
    assert result["file"] is None
    assert result["line_number"] is None