# import module
import random

# is_weak_password () function
def is_weak_password(password):
    if len(password) < 8 or not any(char.isdigit() for char in password):
        return True
    return False

# strong password () function
def generate_strong_password(name):
    
    name_part = name.capitalize() # first word capitalize  
    
    number_part = str(random.randint(100, 999))
    
    special_part = random.choice("!@#$%&*")
    return name_part + number_part + special_part

# input from user
name = input("Enter your name: ")
password = input("Enter your password: ")

if is_weak_password(password):
    password = generate_strong_password(name)
    print("Your password was weak. New strong password:", password)
else:
    print("Your password is strong!")
