def main() -> str:
    try:
        file_name = input("Enter name of the file: ")

        content = []

        while True:
            line = input("Enter new line of content: ")

            if line == "stop":
                break

            content.append(line)

        with open(file_name + ".txt", "w") as f:
            f.write("\n".join(content))

    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")


if __name__ == "__main__":
    main()
