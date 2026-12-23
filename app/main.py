def main() -> None:
    file_name = input("Enter name of the file: ")
    lines = []

    while True:
        line = input("Enter new line of content: ")
        if line == "stop":
            break
        lines.append(f"{line}\n")

    with open(f"{file_name}.txt", "w") as text_file:
        text_file.writelines(lines)


if __name__ == "__main__":
    main()
