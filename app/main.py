def main() -> None:
    name_of_file = input("Enter name of the file: ")
    if not name_of_file.endswith(".txt"):
        name_of_file += ".txt"

    output_file = open(name_of_file, "w")
    new_line = input("Enter new line of content: ")

    while new_line != "stop":
        output_file.write(new_line + "\n")
        new_line = input("Enter new line of content: ")

    output_file.close()


if __name__ == "__main__":
    main()
