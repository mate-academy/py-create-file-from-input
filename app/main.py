def main() -> None:
    file_name = input("Enter name of the file: ")
    lines = []

    while True:
        line = input("Enter new line of content: ")
        if line == "stop":
            break
        lines.append(f"{line}\n")

    with open(f"{file_name}.txt", "w", encoding="utf-8") as output_file:
        output_file.writelines(lines)


if __name__ == "__main__":
    main()
