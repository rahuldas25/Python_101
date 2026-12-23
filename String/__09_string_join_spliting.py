# replace old subString and new subString

s1="happy coding"
test="a-b-c-d"

s2=test.replace("-","*",2)
print(f'replace string: {s2}') # a*b*c-d

# join string
words = "Hello"
result=" _*_ ".join(words)
print(f'Join: {result}') # H _*_ e _*_ l _*_ l _*_ o

#split
word="i-am - python - program"
result=word.split('-',1)  #['i', 'am - python - program']
print(f'Split: {result}') # ['i', 'am', 'python', 'program']

multi_lines="""
multiline
string
.
"""

result=multi_lines.splitlines()
print(f'after splitting multi line : {result}')
