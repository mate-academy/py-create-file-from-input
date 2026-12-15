def main() -> None:
    name = input("Enter name of the file: ")
    line = ""
    dict_file = []
    if name:
        while line.lower() != "stop":
            line = input("Enter new line of content: ")
            if line != "stop":
                dict_file.append(line)
        with open(f"{name}.txt", "a") as file:
            for line in dict_file:
                file.write(line + "\n")


if __name__ == "__main__":
    main()
