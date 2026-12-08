import charts
import dbase


#main menu
def main_menu():
    df = dbase.get_data()
    while True:
        print('\n')
        print("====================================")
        print("Welcome to the Study Data Analysis Program!")
        print("Please select an option:")
        print("1. View Average Study Duration by Subject")
        print("2. View Average Distractions by Location")
        print("3. View Duration vs Distractions")
        print("4. View Number of Study Sessions by Subject")
        print("5. View All Data")
        print("6. Insert New Study Session")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            charts.average_study_duration_by_subject(df)
        elif choice == '2':
            charts.average_distraction_location_call(df)
        elif choice == '3':
            charts.duration_vs_distractions(df)
        elif choice == '4':
            charts.sessions_by_subject(df)
        elif choice == '5':
            df = dbase.get_data()
            print(df)
        elif choice == '6':
            print("Please enter the following details to add a new study session:")
            date = input("Date (DD-MM-YYYY): ")
            start_time = input("Start Time (HH:MM): ")
            subject = input("Subject: ")
            duration_minutes = int(input("Duration (minutes): "))
            distractions_number = int(input("Number of Distractions: "))
            location = input("Location: ")

            dbase.insert_data(date, start_time, subject, duration_minutes, distractions_number, location)
            print("New study session added successfully!")
        elif choice == '0':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

        