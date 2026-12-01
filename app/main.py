def main() -> None:
    name = input("Enter name of the file: ")

    if name == "stop":
        return

    lines = []

    while True:
        line = input("Enter new line of content: ")
        if line == "stop":
            break
        lines.append(line)

    file_name = f"{name}.txt"
    with open(file_name, "w") as file:
        for line in lines:
            file.write(f"{line}\n")


if __name__ == "__main__":
    main()
