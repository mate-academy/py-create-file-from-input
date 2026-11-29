def main() -> None:
    name = input("Enter name of the file: ")
    new_list = []
    while True:
        line = input("Enter new line of content: ")
        if line == "stop":
            break
        new_list.append(line)

    file_name = name + ".txt"
    output_file = open(file_name, "w")
    for element in new_list:
        output_file.write(element + "\n")

    output_file.close()


if __name__ == "__main__":
    main()
