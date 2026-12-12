# Lab 20 - Daily Log Book

# Function to append log entry
def append_entry(filename, entry):
    with open(filename, 'a') as file:
        file.write(entry + '\n')

    print("[SUCCESS] New entry logged to", filename)


# Function to display complete log
def display_log(filename):
    with open(filename, 'r') as file:
        entries = file.readlines()

    print("\n========== DAILY LOG BOOK ==========")

    count = 1
    for entry in entries:
        print("[{:02d}] {}".format(count, entry.strip()))
        count += 1

    print("\nTotal Logged Entries:", len(entries))


# Main program
filename = "daily_log.txt"

# Pre-populate file with sample entries
with open(filename, 'w') as file:
    file.write("09:00 AM - System server startup verified.\n")
    file.write("10:30 AM - Morning attendance synchronized.\n")
    file.write("02:15 PM - Network security patch applied.\n")


while True:
    print("\nSelect an operation:")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    if choice == '1':
        entry = input("Enter log entry: ")
        append_entry(filename, entry)

    elif choice == '2':
        display_log(filename)

    elif choice == '3':
        print("Thank you for using the Daily Log Book. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")