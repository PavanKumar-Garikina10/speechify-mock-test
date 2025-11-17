def read_and_uppercase(filename: str) -> list:
    result = []
    with open(filename, "r") as file:
        for line in file:
            result.append(line.strip().upper())
        return result
if __name__ == "__main__":
    with open("sample.txt", "w") as f:
        f.write("hello\nspeechify\ntest")
    print(read_and_uppercase("sample.txt"))


