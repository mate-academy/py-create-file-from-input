def main() -> None:
    file_name = input("Enter name of the file: ") + ".txt"
    list_lines = []
    while True:
        line = input("Enter new line of content: ")
        if line == "stop":
            break
        list_lines.append(line)

    with open(file_name, "w") as file:
        for line in list_lines:
            file.write(f"{line}\n")


if __name__ == "__main__":
    main()
