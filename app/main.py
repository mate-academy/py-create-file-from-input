def main() -> None:
    file_name = input("Enter name of the file: ")
    lines = []

    while True:
        content = input("Enter new line of content: ")
        if content == "stop":
            break
        lines.append(f"{content}\n")

    with open(f"{file_name}.txt", "w", encoding="utf-8") as file:
        file.writelines(lines)


if __name__ == "__main__":
    main()
