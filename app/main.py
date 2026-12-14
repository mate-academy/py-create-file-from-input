def main() -> str:

    file_name = None

    while file_name is None or len(file_name) == 0:
        file_name = input("Enter name of the file: ").strip()

    with open(f"{file_name}.txt", "w+") as file:
        while True:

            content = input("Enter new line of content: ")

            if len(content) == 4 and content.lower().strip() == "stop":
                print(f'File name: "{file_name}.txt"')
                print("File content:")
                file.seek(0)
                print(file.read())
                break

            file.write(content + "\n")


if __name__ == "__main__":
    main()
