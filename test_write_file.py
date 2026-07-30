from functions.edit_file_contents import write_file

def test() -> None:
    cases = [
        ("lorem.txt", "wait, this isn't lorem ipsum"), 
        ("pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
        ("/tmp/temp.txt", "this should not be allowed")
    ]

    for file, cnt in cases:
        result = write_file("calculator", file, cnt)
        print(result)
        print("")

if __name__ == "__main__":
    test()
