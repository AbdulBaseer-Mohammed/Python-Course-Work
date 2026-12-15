'''
import re 

pattern = r'[0-9]'
text = 'kdjgbdininfifnindnfv'
result = re.findall(pattern, text)

print(result)  # Output: [] since there are no digits in the text
'''
'''
import re 

pattern = r'[abc]'
text = 'kdjgbdininfifnindnfv'
result = re.findall(pattern, text)

print(result)
'''
'''
import re 

pattern = r'\d[1,3]'
text = 'b caa 678 99jhbbbvhvhjvb afd nd'
result = re.findall(pattern, text)

print(result)
'''
'''
import re 

pattern = r'\D'
text = 'b caa 678 99jhbbbvhvhjvb afd nd'
result = re.findall(pattern, text)

print(result)
'''
'''
import re 

pattern = r'\w'
text = 'b caa 678 99jhbbbvhvhjvb afd nd'
result = re.findall(pattern, text)

print(result)
'''
'''
import re 

pattern = r'\W'
text = 'b caa 678 99jhbbbvhvhjvb afd nd'
result = re.findall(pattern, text)

print(result)
'''


