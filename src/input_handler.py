
from pathlib import Path


def collect_input():

    while True:

        print("Paste your terminal error below.")
        print("Type END on a separate line to finish.")

        lines = []

        while True:
            line = input()

            if line == "END":
                break

            lines.append(line)

        raw_error = "\n".join(lines)

        if not raw_error.strip():
            print("No input provided.")

        else:
            break

    command = input("Enter executed command (optional): ")

    while True:

        project_path = input("Enter project path (optional): ").strip()

        if not project_path:
            project_path = None
            break

        elif Path(project_path).is_dir():
            break

        else:
            print("Invalid directory path. Try again.")

    return {
        "raw_error": raw_error,
        "command": command.strip() or None,
        "project_path": project_path
    }


if __name__ == "__main__":
    print(collect_input())
