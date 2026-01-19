# PR test: intentional change for code review agent

def authenticate_user(username, password):
    if username == "admin" and password == "admin123":
        print("Login successful")
        return True
    else:
        print("Invalid credentials")
        return False
