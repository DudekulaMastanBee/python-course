Python 3.10.0 (tags/v3.10.0:b494f59, Oct  4 2021, 19:00:18) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#String Method
# len()--> No of Characters in a given string
a="Python"
len(a)
6
b="Python Course"
len(b)
13
c=""
len(c)
0
d=" "
len(d)
1

#count()--> no of repeated words or chars
count(a)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("twinkle")
2
a.count("t")
5
a.count(" ")
3

#Find a string
#find()
a="Python"
a.find("h")
3
a.find("n")
5
b="Hello"
b.find("l")
2
b.find("ll")
2
a.find("no")
-1
a.find("on")
4
a.find("ol")
-1
a.find("a")
-1

#Escape Sequences
#\t--
#\n-->next line
a="name\nmobileno\tcollege\nmailid\tbranch"
print(a)
name
mobileno	college
mailid	branch
b="name:Mastan Bee\nmobileno:7901064480\tcollege:kits\nmailid:mastanbeedudekula990@gmail.com\tbranch:IT"
print(b)
name:Mastan Bee
mobileno:7901064480	college:kits
mailid:mastanbeedudekula990@gmail.com	branch:IT

#replace()
a="wait until you Succeed"
a.replace("wait","work")
'work until you Succeed'
b="python c"
b.replace("c","DSA")
'python DSA'
b=b.replace("c","DSA")
print(b)
python DSA

#upper()
a="hello"
a.upper()
'HELLO'

#lower()
b="HELLO"
b.lower()
'hello'

#capitalize()
c="python"
c.capitalize()
'Python'

#title()
d="python course"
d.title()
'Python Course'
e="i am in python class"
e.title()
'I Am In Python Class'
e.capitalize()
'I am in python class'
c[0].upper()
'P'

#isupper()
#islower()
#startswith()
#endswith()
#isalpha()
#isdigit()
#isalnum()
a="Java"
a.isupper()
False
a.islower()
False
b="PYTHON"
a.isupper()
False
b.isupper()
True
b.islower()
False
c="data science"
c.startswith("d")
True
c.endswith("e")
True
c.isalpha()
False
d="datascience"
\
d.isaplha()
Traceback (most recent call last):
  File "<pyshell#88>", line 1, in <module>
    d.isaplha()
AttributeError: 'str' object has no attribute 'isaplha'. Did you mean: 'isalpha'?
d.isalpha()
True
e="1234"
e.isdigit()
True
f="massu123"
f.isalnum()
True
g="massu@123"
f.isalnum()
True
g.isalnum()
False
f.isdigit()
False
f.isalpha()
False

#strip()--> remove white spaces
#lstrip()-->remove left side white spaces
#rstrip()--> remove right side white spaces
a="       Mastan Bee     "
a.strip()
'Mastan Bee'
a.lstrip()
'Mastan Bee     '
b.rstrip()
'PYTHON'
a.rstrip()
'       Mastan Bee'

#concatenation()
a="code"
b="gnan"
print(a+b)
codegnan
a.contact(b)
Traceback (most recent call last):
  File "<pyshell#113>", line 1, in <module>
    a.contact(b)
AttributeError: 'str' object has no attribute 'contact'
a.concat(b)
Traceback (most recent call last):
  File "<pyshell#114>", line 1, in <module>
    a.concat(b)
AttributeError: 'str' object has no attribute 'concat'
a="python"
b="course"
print(a+b)
pythoncourse
print(a+" "+b)
python course

fname="Mastan Bee"
lname="Dudekula"
print(fname+lname)
Mastan BeeDudekula
print(fname+" "+lname)
Mastan Bee Dudekula
print(fname.title()+" "+lname.title())
Mastan Bee Dudekula
print((fname+" "+lname).title())
Mastan Bee Dudekula

#slpit()--> seperate
a="c c++ python java"
a.split()
['c', 'c++', 'python', 'java']
a="c,c++,python,java"
a.split()
['c,c++,python,java']
a.split(",")
['c', 'c++', 'python', 'java']
b="i am learning python full stack"
b.split()
['i', 'am', 'learning', 'python', 'full', 'stack']
d.split(",")
['datascience']
b.split(",")
['i am learning python full stack']

#join()-->merge
"".join(b)
'i am learning python full stack'
a="apple","banana","grapes"
"".join(a)
'applebananagrapes'
" ".join(a)
'apple banana grapes'
"!".join(a)
'apple!banana!grapes'
a="apple"
"!".join(a)
'a!p!p!l!e'
a=123
" ".join(str(a))
'1 2 3'
a=1,2,3
"!".join(str(a))
'(!1!,! !2!,! !3!)'

#formatting--> adding extra data
a=3
b=6
print(a+b)
9
print("The sum is",a+b)
The sum is 9
city="vja"
print("The city is",city)
The city is vja

#format method()--> same like formatting but procedure is different
a="motu"
b="patlu"
print("heloo {}{}".format(a,b))
heloo motupatlu
print("heloo {} {}".format(a,b))
heloo motu patlu
print("heloo {} hello {}".format(a,b))
heloo motu hello patlu
print(("heloo {} hello {}".format(a,b)).title())
Heloo Motu Hello Patlu

a=123
b=345
print("sum is {}".format(a*b))
sum is 42435

#fstring
a="massu"
b="dudekula"
print(f"hello {a} {b})
      
SyntaxError: unterminated string literal (detected at line 1)
print(f"hello {a} {b}")
      
hello massu dudekula
print((f"hello {a} {b}").title())
      
Hello Massu Dudekula
a=123
      
b=234
      
print(f"sum is {a}*{b}")
      
sum is 123*234
print(f"sum is {a+b}")
      
sum is 357

a=23
      
b=45
      
print("multipliaction is {}".format(a*b))
      
multipliaction is 1035
print(f"multiplication is {a*b}")
      
multiplication is 1035
