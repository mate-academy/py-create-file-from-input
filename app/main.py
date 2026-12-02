def main() -> None:
    name = input("Enter name of the file: ") + ".txt"
    line = input("Enter new line of content: ")
    lines = []
    while line != "stop":
        lines.append(line)
        line = input("Enter new line of content: ")
    file_name = open(name, "w")
    file_name.write("\n".join(lines))
    file_name.close()
    return


if __name__ == "__main__":
    main()
