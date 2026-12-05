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

def viewProfile(username: str):
    users = readUsers()
    for user in users:
        if user[1] == username:
            return f"Profile ID {user[0]} - {user[1]}"
    return None

def change_password(username: str, new_password: str):
    users = readUsers()
    for user in users:
        if user[1] == username:
            user[2] = hashPassword(new_password)
            with open(FILENAME, "w") as file:
                for item in users:
                    file.write(";".join(item) + "\n")
            return True
    return False
