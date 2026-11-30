def main() -> None:
    file_name = input("Enter name of the file: ")
    content = []
    while True:
        new_line = input("Enter new line of content: ")
        if new_line == "stop":
            break
        else:
            content.append(new_line)

    with open(f"{file_name}.txt", "w") as file_object:
        file_object.write("\n".join(content))


if __name__ == "__main__":
    main()
