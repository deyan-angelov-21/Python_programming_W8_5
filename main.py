import loginLib

def showOptions() -> None:
    print("Options:")
    print("1 - Login")
    print("2 - Register")
    print("0 - Exit")
    return None

def userMenu(user: list) -> None:
    while True:
        print("User menu:")
        print("1 - View profile")
        print("2 - Change password")
        print("0 - Logout")
        choice = input("Your choice: ")
        if choice == "1":
            profile = loginLib.viewProfile(user[1])
            print(f"Profile ID {profile[0]} - {profile[1]}")
        elif choice == "2":
            password = input("Insert new password: ")
            if loginLib.change_password(user[1], password):
                print("Password changed successfully!")
        elif choice == "0":
            print("Logging out...")
            print()
            break
        else:
            print("Unknown option!")
        print()
    return None

def main() -> None:
    print("Program starting.")
    while True:
        showOptions()
        choice = input("Your choice: ")
        if choice == "1":
            username = input("Insert username: ")
            password = input("Insert password: ")
            user = loginLib.login(username, password)
            if user is not None:
                print("Authentication successful!")
                print()
                userMenu(user)
                continue
            else:
                print("Authentication failed!")
        elif choice == "2":
            username = input("Insert username: ")
            password = input("Insert password: ")
            loginLib.register(username, password)
            print("User registration completed!")
        elif choice == "0":
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
        print()
    print()
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()
