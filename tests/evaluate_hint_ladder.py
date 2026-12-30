
from app.ai_provider import get_debugging_analysis

test_cases = [
    {
        "name": "NameError",
        "code": 'name = "Shruti"\nprint(nam)',
        "error": "NameError: name 'nam' is not defined"
    },
    {
        "name": "IndexError",
        "code": "numbers = [10, 20, 30]\nprint(numbers[3])",
        "error": "IndexError: list index out of range"
    },
    {
        "name": "TypeError",
        "code": 'age = 20\nmessage = "Age: " + age',
        "error": 'TypeError: can only concatenate str (not "int") to str'
    },
    {
        "name": "IndentationError",
        "code": 'age = 20\nif age >= 18:\nprint("Adult")',
        "error": "IndentationError: expected an indented block after if statement"
    },
    {
        "name": "SyntaxError",
        "code": 'print("Hello"',
        "error": "SyntaxError: '(' was never closed"
    },
    {
        "name": "KeyError",
        "code": 'student = {"name": "Asha"}\nprint(student["age"])',
        "error": "KeyError: 'age'"
    },
    {
        "name": "ModuleNotFoundError",
        "code": "import nonexistent_package_xyz",
        "error": "ModuleNotFoundError: No module named 'nonexistent_package_xyz'"
    },
    {
        "name": "Wrong Output",
        "code": "numbers = [10, 20, 30]\naverage = sum(numbers) / len(numbers) + 1\nprint(average)",
        "error": "No exception. Expected average is 20, but actual output is 21."
    },
    {
        "name": "Infinite Loop",
        "code": "i = 0\nwhile i < 3:\n    print(i)",
        "error": "Program does not terminate because the loop condition remains true."
    },
    {
        "name": "Mutable Default Argument",
        "code": '''def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("A"))
print(add_item("B"))''',
        "error": "Unexpected output: ['A'] followed by ['A', 'B']. Expected independent lists."
    }
]

required_fields = [
    "error_type",
    "root_cause",
    "concept",
    "hint_1",
    "hint_2",
    "hint_3",
    "fix_explanation",
    "fixed_code"
]

passed = 0

for index, case in enumerate(test_cases, start=1):
    print(f"\n{'=' * 50}")
    print(f"TEST {index}/10: {case['name']}")
    print("=" * 50)

    result = get_debugging_analysis(case["code"], case["error"])

    if result is None:
        print("FAIL: No analysis returned.")
        continue

    missing = [
        field for field in required_fields
        if not isinstance(result.get(field), str) or not result[field].strip()
    ]

    if missing:
        print("FAIL: Missing or invalid fields:", missing)
        continue

    print("Root cause:", result["root_cause"])
    print("\nHint 1:", result["hint_1"])
    print("\nHint 2:", result["hint_2"])
    print("\nHint 3:", result["hint_3"])
    print("\nFix explanation:", result["fix_explanation"])
    print("\nFixed code:\n", result["fixed_code"])

    passed += 1
    print("\nSTRUCTURE: PASS")

print(f"\n{'=' * 50}")
print(f"STRUCTURAL RESULTS: {passed}/10 passed")
print("=" * 50)
