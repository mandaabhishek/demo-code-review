from auth import authenticate_user
from db import get_user

user = authenticate_user("admin", "admin123")
if user == True:
    print(get_user("test@example.com"))
