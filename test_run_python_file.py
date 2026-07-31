from functions.run_file import run_python_file

def test() -> None:
    cases = [
        ("calculator", "main.py", None),
        ("calculator", "main.py", ["3 + 5"]),
        ("calculator", "tests.py", None),
        ("calculator", "../main.py", None),
        ("calculator", "nonexistent.py", None),
        ("calculator", "lorem.txt", None),
    ]

    for tup in cases:
        dir, file, args = tup
        if args is None:
            res = run_python_file(dir, file)
        else:
            res = run_python_file(dir, file, args)

        print(f'Result for "{file}":')
        print(res)
        print()

if __name__ == "__main__":
    test()
