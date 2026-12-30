def main() -> None:
    file_name = input("Enter name of the file: ").strip()
    lines = []

    while True:
        line = input("Enter new line of content: ")
        if line == "stop":
            break
        lines.append(line)

    output_path = f"{file_name}.txt"
    content = "\n".join(lines)
    if lines:
        content += "\n"

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(content)


if __name__ == "__main__":
    main()
