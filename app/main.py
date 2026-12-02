def main() -> None:
    name = input("Enter name of the file: ")
    strings = []
    while True:
        string = input("Enter new line of content: ")
        if string == "stop":
            break
        strings.append(string)

    with open(f"{name}.txt", "w", encoding="utf-8") as file:
        for line in strings:
            file.write(f"{line}\n")


if __name__ == "__main__":
    main()
