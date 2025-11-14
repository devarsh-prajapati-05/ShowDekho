import re 

def validate(name):
    return re.search('[0-9]+', name) is None

# print(validate('devarshsad123 12 3 world'))