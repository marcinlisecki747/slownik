from funkcje.statistic import *
from funkcje.users import add_new_user
from funkcje.data import save_data, read_data, print_all_data

def menu():
    print("\n===== MENU =====")
    print("1  - Add new user")
    print("2  - Show all users")
    print("3  - Find user by id")
    print("4  - Find users by name")
    print("5  - Delete user by id")
    print("6  - Update user name")
    print("7  - Update user surname")
    print("8  - Update birth date")
    print("9  - Add/remove grades")
    print("10 - Count all users")
    print("11 - Count users with missing name")
    print("12 - Show math average for user")
    print("13 - Show polish average for user")
    print("14 - Show english average for user")
    print("15 - Show overall average")
    print("16 - Best student in subject")
    print("17 - Subject average for all users")
    print("0  - Save and exit")

def main():
    data = read_data()
    while True:
        menu()
        choice = input("Choose option: ")
        if choice == "1":
            user = add_new_user(data)
            data.append(user)

        elif choice == "2":
            print_all_data(data)

        elif choice == "3":
            user_id = int(input("Enter id: "))
            user = find_user_by_id(data, user_id)
            show_one_user(user)

        elif choice == "4":
            name = input("Enter name: ")
            users = find_users_by_name(data, name)
            for user in users:
                show_one_user(user)

        elif choice == "5":
            user_id = int(input("Enter id: "))
            if delete_user_by_id(data, user_id):
                print("User deleted.")
            else:
                print("User not found.")

        elif choice == "6":
            user_id = int(input("Enter id: "))
            new_name = input("New name: ")
            if update_user_name(data, user_id, new_name):
                print("Name updated.")
            else:
                print("User not found.")

        elif choice == "7":
            user_id = int(input("Enter id: "))
            new_surname = input("New surname: ")
            if update_user_surname(data, user_id, new_surname):
                print("Surname updated.")
            else:
                print("User not found.")

        elif choice == "8":
            user_id = int(input("Enter id: "))
            new_date = input("New birth date: ")
            if update_user_birth_date(
                    data,
                    user_id,
                    new_date):
                print("Birth date updated.")
            else:
                print("User not found.")

        elif choice == "9":
            add_or_remove_grades(data)

        elif choice == "10":
            print("Total users:",count_all_users(data))

        elif choice == "11":
            print("Users with missing name:",count_users_with_missing_name(data))

        elif choice == "12":
            user_id = int(input("Enter id: "))
            user = find_user_by_id(data, user_id)
            if user:
                avg = average_math_for_user(user)
                print("Math average:", avg)

        elif choice == "13":
            user_id = int(input("Enter id: "))
            user = find_user_by_id(data, user_id)
            if user:
                avg = average_polish_for_user(user)
                print("Polish average:", avg)

        elif choice == "14":
            user_id = int(input("Enter id: "))
            user = find_user_by_id(data, user_id)
            if user:
                avg = average_english_for_user(user)
                print("English average:", avg)

        elif choice == "15":
            user_id = int(input("Enter id: "))
            user = find_user_by_id(data, user_id)
            if user:
                avg = overall_average_for_user(user)
                print("Overall average:", avg)

        elif choice == "16":
            subject = input("Subject (mathematics/polish/english): ")
            best = best_student_in_subject(data,subject)
            show_one_user(best)

        elif choice == "17":
            subject = input("Subject (mathematics/polish/english): ")
            avg = subject_average_for_all_users(data,subject)
            print("Average:", avg)

        elif choice == "0":
            save_data(data)
            print("Dane zapisane")
            break

        else:
            print("Nie ma opcji gościu czytaj uważnie")
main()