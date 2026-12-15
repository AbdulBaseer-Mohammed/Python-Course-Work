'''
#square brackets
import re 
pattern = r'[0-9]'
text = 'bcaa67899odDSfsdfhd '
res = re.findall(pattern,text)

print(res)
'''
'''
#parthesis is used check the exact one
import re 
pattern = r'(bc)'
text = 'bcaa67899odDSfsdfhd '
res = re.findall(pattern,text)

print(res)
'''
'''
#{ }is used for length purpose
#\d is used for the figuring  out the integer 
import re 
pattern = r'\d{3}'
text = 'bcaa67899odDSfsdfhd '
res = re.findall(pattern,text)

print(res)
'''
'''
# D is used for 
import re 
pattern = r'\D'
text = 'b caa 678 99odDSf sdf hd '
res = re.findall(pattern,text)

print(res)
'''
'''
# w is for the only for spaces or 'W' is for no spaces
import re 
pattern = r'\w'
text = 'bcaa67899odDSfsdfhd '
res = re.findall(pattern,text)

print(res)
'''
'''
import re 
pattern = r'\W'
text = 'bcaa67899odDSfsdfhd '
res = re.findall(pattern,text)

print(res)
'''
'''
import re 
pattern = r'\S'
text = 'bcaa67899odDSfsdfhd '
res = re.findall(pattern,text)

print(res)
'''