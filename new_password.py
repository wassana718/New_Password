# import module

import re
import random
import string

# strong password () function 
def suggest_password(name):
    name_part = name.capitalize()
    number_part = str(random.randint(10, 99))
    special_part = random.choice("!@#$%^&*")

    password = name_part + number_part + special_part
    return password

# check password () function
def check_password(password):
    # check digit, uppercase, lowercase letter, and symbol 
    if len(password) < 8:
        return False 
    if re.search(r"\d", password) is None:
        return False
    if re.search(r"[A-Z]", password) is None:
        return False
    if re.search(r"[!@#$%^&*]", password) is None:
        return False
    return True

# input from user
name = input("Enter your name: ")
password = input("Enter your password: ")

# print password, or suggest password
if check_password(password):
    print("Strong password")

else:
    print("Weak password")
    password = suggest_password(name)
    print("Suggest Strong password: ", password)


