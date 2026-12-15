'''import re 

name = input("Enter your name: ")
pattern = r'^[a-zA-Z]{2,15}( [a-zA-Z]{2,15})+$'
res = re.match(pattern, name)

print("Valid name" if res else  "Invalid name")  # Pattern to match only letters
'''
'''
import re
email = input("Enter your email: ")
pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
res = re.match(pattern, email)      

print("Valid email" if res else  "Invalid email")  # Pattern to match valid email addresses

'''
'''
import re
phone = input("Enter your phone number: ")  
pattern = r'^\+?\d{1,3}[- ]?\(?\d{1,4}\)?[- ]?\d{1,4}[- ]?\d{1,9}$'
res = re.match(pattern, phone)
print("Valid phone number" if res else  "Invalid phone number")  # Pattern to match valid phone numbers with optional country code and separators

'''

import re
password = input("Enter your password: ")   
pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$'
res = re.fullmatch(pattern, password)
print("Valid password" if res else  "Invalid password")  # Pattern to match strong passwords with at least one uppercase letter, one lowercase letter, one digit, one special character, and a minimum length of 8 characters