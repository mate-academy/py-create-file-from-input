def main() -> None:
    name = input("Enter name of the file: ")
    lines = []
    while True:
        line = input("Enter new line of content: ")
        if line == "stop":
            break
        lines.append(line)

    with open(f"{name}.txt", "w") as output:
        for line in lines:
            output.write(line + "\n")


if __name__ == "__main__":
    main()
