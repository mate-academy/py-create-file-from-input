def main() -> None:
    file_name = input("Enter name of the file: ")
    result_file = open(file_name + ".txt", "w")
    file_str = input("Enter new line of content: ")
    while file_str != "stop":
        result_file.write(file_str + "\n")
        file_str = input("Enter new line of content: ")

    result_file.close()


if __name__ == "__main__":
    main()
