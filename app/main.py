def main() -> None:
    filename = input("Enter name of the file: ")
    lines = []
    while True:
        line = input("Enter new line of content: ")
        if line == "stop":
            break
        lines.append(line)
    with open(f"{filename}.txt", "w", encoding="utf-8") as file:
        if lines:
            file.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
