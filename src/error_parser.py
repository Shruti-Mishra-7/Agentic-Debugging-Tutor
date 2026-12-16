import re

def parse_error(raw_error):

    error_match = re.search(
        r"^([\w.]*(?:Error|Exception))(?::[ \t]*(.*))?\Z",
        raw_error.strip(),
        re.MULTILINE
    )

    file_matches = re.findall(
        r'^[ \t]*File "([^"]+)", line ([0-9]+)',
        raw_error,
        re.MULTILINE
    )

    error_type = None
    message = raw_error.strip()
    file_path = None
    line_number = None

    if error_match:
        error_type = error_match.group(1)
        message = error_match.group(2) or ""

    if file_matches:
        file_path = file_matches[-1][0]
        line_number = int(file_matches[-1][1])

    return {
        "error_type": error_type,
        "message": message,
        "file": file_path,
        "line_number": line_number
    }


if __name__ == "__main__":

    from src.input_handler import collect_input

    user_input = collect_input()

    result = parse_error(user_input["raw_error"])

    print(result)