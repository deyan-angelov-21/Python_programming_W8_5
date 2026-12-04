import hashlib

FILENAME = "credentials.txt"

def hashPassword(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()

def readUsers() -> list:
    users = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                if line.strip():
                    users.append(line.strip().split(";"))
    except FileNotFoundError:
        pass
    return users

def register(username: str, password: str) -> None:
    users = readUsers()
    userID = len(users)
    hashedPassword = hashPassword(password)
    with open(FILENAME, "a") as file:
        file.write(f"{userID};{username};{hashedPassword}\n")
    return None

def login(username: str, password: str):
    users = readUsers()
    hashedPassword = hashPassword(password)
    for user in users:
        if user[1] == username and user[2] == hashedPassword:
            return user
    return None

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
            print(f"Profile ID {user[0]} - {user[1]}")
        elif choice == "2":
            print("Not implemented.")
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
            user = login(username, password)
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
            register(username, password)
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

main()
