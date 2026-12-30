from pathlib import Path


def main() -> None:
    raw_name = input("Enter name of the file: ").strip()
    if not raw_name:
        raw_name = "output"

    file_path = Path(raw_name)
    if file_path.suffix.lower() != ".txt":
        file_path = file_path.with_suffix(".txt")

    lines = []
    print("Enter content of file (type 'stop' to finish):")

    while True:
        line = input("Enter new line of content: ")
        if line == "stop":
            break
        lines.append(line)

    content = "\n".join(lines)
    if lines:
        content += "\n"

    file_path.write_text(content, encoding="utf-8")
    print(f"File saved: {file_path}")


if __name__ == "__main__":
    main()
