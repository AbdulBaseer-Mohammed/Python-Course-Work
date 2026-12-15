''' 
import re

name = input("Enter the name: ")
pattern = r'^[a-zA-Z]{2,15}( [a-zA-Z]{2,15})+$'
res = re.fullmatch(pattern,name)

print("Valid name" if res else "Invalid name")
'''
'''
import re

username = input("Enter the name: ")
pattern = r'^[a-z0-9\._]{1,}$'
res = re.fullmatch(pattern,username)

print("Valid username" if res else "Invalid username")
'''

'''
import re

email = input("Enter the name: ")
pattern = r'^[a-zA-z0-9\._]+@[a-zA-z0-9\._]+\.[a-z]{2,}$'
res = re.fullmatch(pattern,email)

print("Valid email" if res else "Invalid email")
'''

'''
import re
phonenumber = input("Enter the name: ")
pattern = r'^(?:\+91|0) ?[6-9]\d{9}$'
res = re.fullmatch(pattern, phonenumber ) 

print("Valid phonenumber" if res else "Invalid phonenumber")
'''

import re
password = input("Enter your password: ")   
pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$'
res = re.fullmatch(pattern, password)
print("Valid password" if res else  "Invalid password")