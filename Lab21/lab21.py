# Document Statistics Analyzer

# Creating sample document
f = open("document.txt", "w")
f.write("Artificial Intelligence is transforming modern industries.\n")
f.write("Python provides powerful libraries for text processing and data analysis.\n")
f.write("Developers use file handling to store and retrieve persistent records.\n")
f.write("Modular programming ensures code is clean, reusable, and easy to maintain.")
f.close()


def get_document_statistics(filename):
    f = open(filename, "r")
    data = f.read()
    f.close()

    line_count = len(data.splitlines())
    word_count = len(data.split())
    char_count = len(data)

    return line_count, word_count, char_count


def display_document(filename):
    f = open(filename, "r")
    lines = f.readlines()
    f.close()

    print("\n--- Document Preview ---")
    for i in range(len(lines)):
        print(i + 1, "|", lines[i].strip())


while True:
    print("\nDOCUMENT STATISTICS ANALYZER")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        line, word, char = get_document_statistics("document.txt")

        print("\n------ DOCUMENT REPORT ------")
        print("Target File     : document.txt")
        print("Total Lines     :", line)
        print("Total Words     :", word)
        print("Total Characters:", char)

    elif choice == "2":
        display_document("document.txt")

    elif choice == "3":
        print("Thank you for using Document Statistics Analyzer. Goodbye!")
        break

    else:
        print("Invalid choice!")