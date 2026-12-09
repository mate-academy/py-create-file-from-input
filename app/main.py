def main() -> None:
    file_name = input("Enter name of the file: ")
    lines = []
    line_of_content = input("Enter new line of content: ")
    while line_of_content != "stop":
        lines.append(line_of_content)
        line_of_content = input("Enter new line of content: ")
    file_with_content = open(file_name + ".txt", "a")
    for line in lines:
        file_with_content.write(line + "\n")
    file_with_content.close()


if __name__ == "__main__":
    main()
