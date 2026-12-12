# Keyword Search Utility

# Creating sample report
f = open("report.txt", "w")
f.write("Annual Technology and AI Progress Report.\n")
f.write("The adoption of Artificial Intelligence accelerated across business units.\n")
f.write("AI algorithms improved diagnostic accuracy in healthcare operations.\n")
f.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
f.write("The company plans further investments in AI research and machine learning.\n")
f.close()


def search_keyword(filename, keyword):
    f = open(filename, "r")
    count = 0

    print("\n--- Search Results for:", keyword, "---")

    for i, line in enumerate(f, start=1):
        if keyword.lower() in line.lower():
            print("Line", i, ":", line.strip())
            count = count + line.lower().count(keyword.lower())

    f.close()

    print("\nTotal occurrences of", keyword, ":", count)


def display_document(filename):
    f = open(filename, "r")

    print("\n--- Full Report Document ---")

    for i, line in enumerate(f, start=1):
        print(i, "|", line.strip())

    f.close()


while True:
    print("\nKEYWORD SEARCH UTILITY")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        keyword = input("Enter keyword to search: ")
        search_keyword("report.txt", keyword)

    elif choice == "2":
        display_document("report.txt")

    elif choice == "3":
        print("Thank you for using Keyword Search Utility. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")