import csv

# Creating sample CSV file
f = open("students_data.csv", "w", newline="")
writer = csv.writer(f)

writer.writerow(["RollNo", "Name", "Subject", "Marks"])

writer.writerow([101, "Aman", "Python", 85])
writer.writerow([102, "Riya", "Python", 52])
writer.writerow([103, "Karan", "Python", 45])
writer.writerow([104, "Meha", "Python", 78])
writer.writerow([105, "Rohit", "Python", 38])
writer.writerow([106, "Pooja", "Python", 62])

f.close()


def read_all_students(filename):
    f = open(filename, "r")
    reader = csv.DictReader(f)

    print("\n------ ALL ENROLLED STUDENTS ------")
    print("Roll No   Name       Subject    Marks")

    count = 0

    for row in reader:
        print(row["RollNo"], "    ", row["Name"],
              "    ", row["Subject"], "    ", row["Marks"])
        count = count + 1

    print("Total Records:", count)
    f.close()


def filter_students_above_threshold(filename):
    f = open(filename, "r")
    reader = csv.DictReader(f)

    print("\n------ STUDENTS WITH MARKS > 50 ------")
    print("Roll No   Name       Subject    Marks")

    count = 0

    for row in reader:
        if int(row["Marks"]) > 50:
            print(row["RollNo"], "    ", row["Name"],
                  "    ", row["Subject"], "    ", row["Marks"])
            count = count + 1

    print("Qualified Students Count:", count)
    f.close()


while True:
    print("\nSTUDENT RESULT ANALYSIS SYSTEM")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        read_all_students("students_data.csv")

    elif choice == "2":
        filter_students_above_threshold("students_data.csv")

    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")