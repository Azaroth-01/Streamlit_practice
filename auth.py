import bcrypt
from db import get_db


db=get_db()
users=db["users"]

def signup(name,email,password):

    if users.find_one({"email":email}):
        return False, "Email already exists"
    

    hashed_password=bcrypt.hashpw(password.encode("utf-8"),bcrypt.gensalt())

    users.insert_one({"name":name,"email":email,"password":hashed_password})
    return True,"User created"


def login(email,password):
    user=users.find_one({"email":email})

    if not user:
        return False ,"USer does not exist"
    

    if bcrypt.chekpw(password.encode("utf-8"), user["password"]):
        return True, user
    else:
        return False,"incorrect password"

