def main() -> None:
    filename = input("Enter file name: ")
    lines = []
    while True:
        line = input(
            "Enter content line (or 'stop' to finish): "
        )
        if line == "stop":
            break
        lines.append(line)
    with open(filename, "w", encoding="utf-8") as file:
        if lines:
            file.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
