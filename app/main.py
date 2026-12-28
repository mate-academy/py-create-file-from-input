def main() -> None:
    file_name = input("Enter name of the file: ")
    answers = []
    while True:
        answer = input("Enter new line of content: ")
        if answer == "stop":
            break
        answers.append(answer)

    with open(
            file_name + ".txt", "w", encoding="utf-8"
    ) as final_result:
        for answer in answers:
            final_result.write(f"{answer}\n")


if __name__ == "__main__":
    main()
