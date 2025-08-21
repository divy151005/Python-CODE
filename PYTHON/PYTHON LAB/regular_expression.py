# import re
# txt="hello world !"
# if re.search("^hello",txt):#search()
#     print("the string is matched")

# import re 
# txt="hello world"
# print(re.search("/s",txt))
import re 
# txt="hello world"
# print(re.search("$ world",txt))
pattern ="discipline"
text ='''We all have our dreams and wishes to fulfil,
 and we are all fighting for those every day. 
 Discipline is the key to achieving any kind of success.
 Being disciplined is an important part of every individual; 
 it helps us to follow a successful path. 
 Read this article to learn more about the importance of being 
 disciplined and also how to write a paragraph on discipline.'''
match = re.search(pattern, text)
if match:
    print("Pattern found at index", match.start())
else:
    print("Pattern not found") 
matches = re.finditer(pattern, text)
for match in matches:
    print(match.span())