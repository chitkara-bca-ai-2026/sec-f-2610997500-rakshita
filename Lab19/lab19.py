# Lab 19 - Student Notes Management System

import os

# Function to write notes
def write_notes(filename, content):
    with open(filename, 'w') as file:
        file.write(content)

    print("[SUCCESS] Notes successfully saved to", filename)


# Function to read notes
def read_notes(filename):
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            return file.read()
    else:
        return "No notes file exists yet."


# Main menu
while True:
    print("\n==============================")
    print(" STUDENT NOTES MANAGEMENT SYSTEM")
    print("==============================")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    if choice == '1':
        content = input("Enter notes to save: ")
        write_notes("notes.txt", content)

    elif choice == '2':
        notes = read_notes("notes.txt")
        print("\n--- Notes Content (notes.txt) ---")
        print(notes)

    elif choice == '3':
        print("Thank you for using the Notes Management System. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")