# Student Marks File Handling Tool

# Creating sample file
f = open("student_marks.txt", "w")
f.write("Aman,85\n")
f.write("Riya,92\n")
f.write("Karan,78\n")
f.close()


def store_student(filename, name, marks):
    f = open(filename, "a")
    f.write(name + "," + str(marks) + "\n")
    f.close()

    print("[SUCCESS] Record for", name, "stored successfully!")


def display_and_calculate_average(filename):
    f = open(filename, "r")

    total_marks = 0
    count = 0

    print("\n========== STUDENT MARKS ==========")
    print("No.   Student Name     Marks Obtained")
    print("-----------------------------------")

    for line in f:
        data = line.strip().split(",")

        name = data[0]
        marks = int(data[1])

        count = count + 1
        total_marks = total_marks + marks

        print(count, "    ", name, "          ", marks)

    f.close()

    if count > 0:
        average = total_marks / count

        print("-----------------------------------")
        print("Total Students:", count)
        print("Total Marks:", total_marks)
        print("Class Average:", round(average, 2))
    else:
        print("No student records found!")


while True:
    print("\nSTUDENT MARKS FILE HANDLING TOOL")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        display_and_calculate_average("student_marks.txt")

    elif choice == "2":
        name = input("Enter Student Name: ")
        marks = int(input("Enter Marks (0-100): "))

        if marks >= 0 and marks <= 100:
            store_student("student_marks.txt", name, marks)
        else:
            print("Invalid marks! Enter marks between 0 and 100.")

    elif choice == "3":
        print("Thank you for using Student Marks File Tool. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")