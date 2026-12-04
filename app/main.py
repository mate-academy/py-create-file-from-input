def main() -> None:
    write_file = input("Enter name of the file: ")
    write_file += ".txt"
    file_out = open(write_file, "w")
    data = []
    next_line = input("Enter new line of content: ")

    while next_line != "stop":
        data.append(next_line)
        next_line = input("Enter new line of content: ")
    if data != []:
        file_out.write("\n".join(data) + "\n")


if __name__ == "__main__":
    main()
