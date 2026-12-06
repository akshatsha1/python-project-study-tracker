
import csv
import os
import matplotlib.pyplot as plt

FILE = "study_data.csv"


# Function to add study session
def add_session():
    day = input("Enter day: ")
    subject = input("Enter subject: ")
    hours = float(input("Enter study hours: "))

    with open(FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([day, subject, hours])

    print("Study session added successfully!")


# Function to view study sessions
def view_sessions():
    if not os.path.exists(FILE):
        print("No records found.")
        return

    with open(FILE, "r") as file:
        reader = csv.reader(file)

        print("\n--- Study Sessions ---")
        for row in reader:
            print(row)


# Function to display weekly summary
def weekly_summary():
    total = 0
    subjects = {}

    if not os.path.exists(FILE):
        print("No records found.")
        return

    with open(FILE, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            day, subject, hours = row
            hours = float(hours)

            total += hours
            subjects[subject] = subjects.get(subject, 0) + hours

    print("\n--- Weekly Summary ---")
    print("Total Study Hours:", total)

    for subject, hours in subjects.items():
        print(subject, ":", hours, "hours")


# Function to display chart
def display_chart():
    subjects = {}

    if not os.path.exists(FILE):
        print("No records found.")
        return

    with open(FILE, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            day, subject, hours = row
            subjects[subject] = subjects.get(subject, 0) + float(hours)

    if not subjects:
        print("No records found.")
        return

    plt.bar(subjects.keys(), subjects.values())
    plt.title("Weekly Study Tracker")
    plt.xlabel("Subjects")
    plt.ylabel("Study Hours")
    plt.show()


# Main menu
def main():
    while True:
        print("\n===== WEEKLY STUDY TIME TRACKER =====")
        print("1. Add Study Session")
        print("2. View Study Sessions")
        print("3. Weekly Summary")
        print("4. Display Charts")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            weekly_summary()
        elif choice == "4":
            display_chart()
        elif choice == "5":
            print("Thank you for using Study Tracker!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
