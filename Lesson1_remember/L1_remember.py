from operator import truediv

age=25
name='Ivan'

'''
int - целые числа
float - дробные
str - строки
bool - логический 
'''
said = 'she said "Hello"'
print(said)

my_string='''This is multyline string.
We've wrapped the text.'''
print(my_string)

raw_string=r"C:\Program Files\Maria\Python"
print(raw_string)

s1="Hello world"
print(type(s1))
s2=5
print(type(s2))
s3=True
print(type(s3))
s4=3.8
print(type(s4))

# действия со строками
s1='Zeleno'
s2='Glazka'
print(s2+s1)

words = ['Hello', 'World', 'and', 'Python!']
result = '---'.join(words)
print(result)

st = 'ab'*7
print(st)

st=35*'*'
print(st)

s1='Moshe Pupkin'
s2='Vasya'
if s2 in s1:
    print('User Vasya is in our Database')
else:
    print('User Vasya not in our Database')

st='a'
if st=='a' or st=='b' or st=='c' or st=='d':
    print('YES')

if st in 'abcd':
    print('YES')

ln=len('Zelenoglazka')
print(ln)

st='Python'
print(st[0])
print(st[0:3])
print(st[2:5])
print(st[4:6])

my_string="Hello world"
print(my_string[::2])

reversed_str=my_string[::-1]
print(reversed_str)

my_substr=my_string[1:10:3]
print(my_substr)
print(st[:10])

name='Alice'
age=30
fotmatted_string=f"Hello! my name is {name} and I'm {age} years old"
print(fotmatted_string)

#find(substr,indstart,indend)
s='AbrakadabraAbrakadabraAbrakadabra'
str='bra'
print(s.find(str))
print(s.rfind(str))
print(s.find('add')) #-1

print(s.count('bra',4))
print(s.count('bra',4,10))

print(s.lower())
print(s.upper())
print(s)

s="Cat, Dog, Hamster  Rabbit, Pig"
print(s.split())
print(s.split(','))
print(s.split(',',2))

s='Hi!'
print(s.rjust(10, '*'))
print(s.ljust(10, '*'))

test=["login","cart","API"]
for t in test:
    print(t.ljust(15),"OK")

order = "125"
print(order.rjust(8,"0"))

print(s.isalpha())
print(s.isdigit())

text="QA automation with Python"
pos=text.index("automation")
print(pos)

pos=text.index("automation",1)
print(pos)

text = "I like Java"
print(text.replace("Java","Python"))

text="2026-07-03"
new_text=text.replace("-", "/")
print(new_text)

age=15
if age>=18:
    print("Adult")

# bun = 35
# money = int(input("Enter money you have"))
# if money>=35:
#     print("you can bye a bun")
# else:
#     print("no,no,no!")

score=85
if score >=90:
    print("A")
elif score >=70:
    print("B")
else:
    print("C")

age=20
result="Adult" if age>=18 else "Child"
print(result)
# ---------------------------------------------
for i in range(5):
    print(i+1)

for i in range(23,26):
    print(i)

for i in range (10,20,3):
    print(i)

x=1
while x<5:
    print (x)
    x+=1

str="Hi, loop!"
for i in str:
    if i==",":
        break
    print(i)






