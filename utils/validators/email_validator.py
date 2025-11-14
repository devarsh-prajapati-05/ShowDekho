import re

def validate(email):
    pattern = "^([A-Za-z0-9]+[._+\\-]?)+[A-Za-z0-9]+@([A-Za-z0-9]+[.\\-]?)+[A-Za-z0-9]+\\.[A-Za-z0-9]+$"
    if re.search(pattern, email)is None : 
        return False
    return True
# print(validate('dev@gmail.com'))