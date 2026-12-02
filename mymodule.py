'''def greetings(name):
    print("welcome",name)'''

'''a=7
b=9
print(a+b)'''

'''a=int(input("Enter a val:"))
b=int(input("enter b val:"))
print(a+b)'''

'''details={"idnos":[1,2,3,4],
         "names":["massu","mastanbee","pooja","shanili"],
         "marks":[100,90,80,70]}'''

'''if __name__="__main__":
    a=[10,20,30,40,50]
    a.extend("code")
    print(a)'''

'''def dummy() :
    if __name__=="__main__":
        print("this program is run as script") # without import satement in the module file the is output
    else :
        print("this program is run as module") # it prints when the import statements is used then onlt this is as output
dummy()'''

#math module
'''
import math
print(math.pi)
print(math.pi*3)
print(math.log(10))
print(math.sin(30))
print(math.cos(60))
print(math.tan(45))
print(math.sqrt(2))
print(math.pow(2,4))
print(math.ceil(2.1))
print(math.floor(4.8))
print(pi)''' # error we have use this with math only

'''from math import pi,sqrt,log
print(pi,sqrt(2),log(20))
print(math.pi)''' # error becouse we already defined the math


#sys module
'''import sys # used to know about the system
print(sys.path)
for i in sys.path :
    print(i)
print(sys.version)
#import sys
print(sys.version)'''

# os module
#import os
'''print(os.path)
print(os.getcwd()) #prints the current working directory
print(os.listdir())
print(os.mkdir("oct30"))
print(os.listdir())'''

'''print(os.chdir("C:\\Users\\masta\\Downloads"))
print(os.listdir())'''

#random module---> to generate random numbers in python,randint()function is used. this function is defined in random module
#sample()
'''import random
a=random.sample(range(20,50),4) # it stops at 49 and print the desired number
print(a)'''

#randint()
'''import random
a=random.randint(60,80) # it includes 80 also and print only one number
print(a)'''

#choice()
'''import random
a=[2,3,4,6,7,8,9]
b=random.choice(a)
print(b)'''


#task--> dice
import random
'''def dice() :
    n=int(input("Enter the roll of Dice:"))
    b=random.randint(1,6)
    print(b)
    option=int(input("Enter the option 1. yes 2. no:"))
    if option==1 :
        dice()
    else :
        return
dice()'''


'''while True:
    n=int(input("Enter the roll of Dice:"))
    b=random.randint(1,6)
    print(b)
    option=int(input("Enter the option 1. yes 2. no:"))
    if option==1 :
        pass
    else :
        break'''



#calendar Module
'''import calendar
year=2027
month=11
print(calendar.month(year,month))''' # here calender is an import module, month is an attribute

'''import calendar
year=2127
print(calendar.calendar(year))''' # here 1st calendar is a module and 2nd calendar is an attribute

'''import calendar
year=int(input())
month=int(input())
print(calendar.month(year,month))'''

#Date & time module
'''from datetime import date
a=date.today()
print(a)'''

'''import datetime
a=datetime.datetime.now()
print(a)'''

'''import time
a=time.time()
print(a) # epoch time ---> is an time that is in seconds from 1 jan to 1970 to till now

b=time.localtime(a)
print(b)

print(f"todays date {b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"present time {b.tm_hour}-{b.tm_min}-{b.tm_sec}")
print(f"present day {b.tm_wday}-{b.tm_yday}-{b.tm_isdst}")'''



#re module
#regex(Regular expression)--> these are powerful tools(module) embidded in python which is mainly used to find a pattern with in a
#                             given string Or statements or files and mainly used for text manupulation.
'''a=f"codgnan\nis\tin\nvij" # the escape characters can work
print(a)'''

'''a="codegnan is in vij"
print(a)'''

'''a="codgnan\nis\tin\nvij"
print(a)'''

#rstring (rawstring)--> it displays the string without any modification
'''a=r"codgnan\nis\tin\nvij" # the out is codgnan\nis\tin\nvij
print(a)'''

#sequence characters --> these are used to perform the actions in the raw string

#\w--> it matches alphanumeric
#\W--> it matches non-aplhanumeric
#\d--> it matches any digit
#\D--> it matches non-digit
#\s--> it represents white spaces
#\S--> it represents non-white spaces
#\A--> matches at the starting of the string
#\Z--> matches at the ending of the string

#compile(),search(),findall(),split(),sub()

import re
#a="map mat cat money cash code cap maths mug dog donkey"

#complie() --> it does not do anything it just prints the statement
'''b=re.compile(r"m\w",a) # the output is m\\w
print(b)'''

#search()--> it retrieves only one string the length of the string depends on the \w present in the complie function.
#            to overcome that we use + after \w if prints the total one matched string
'''c=b.search(a) # ouput is ma
print(c)'''

'''c=re.search(r"m\w+",a) #output map
print(c)'''

#findall() --> it retrieves all the matched elements for the user input
'''e=re.findall(r"m\w+",a) # output ['map', 'mat', 'money', 'maths', 'mug']
print(e)'''

'''e=re.findall("m\w+",a) # output ['map', 'mat', 'money', 'maths', 'mug']
print(e)'''

#split()--> used to remove the user desired character from the input and adds space in place of removed character
'''b=re.split(r"m",a)#output ['', 'ap ', 'at cat ', 'oney cash code cap ', 'aths ', 'ug dog donkey']
print(b)'''

'''b=re.split(r"\s",a)# output ['map', 'mat', 'cat', 'money', 'cash', 'code', 'cap', 'maths', 'mug', 'dog', 'donkey'] 
print(b)'''

'''b=re.split(r"\S",a)# output  ['', '', '', ' ', '', '', ' ', '', '', ' ', '', '', '', '', ' ', '',
#                            '', '', ' ', '', '', '', ' ', '', '', ' ', '', '', '', '', ' ', '', '',
#                            ' ', '', '', ' ', '', '', '', '', '', '']--> it add spaces
print(b)'''

'''b=re.split(r"m\s",a)# output ['map', 'mat', 'cat', 'money', 'cash', 'code', 'cap', 'maths', 'mug', 'dog', 'donkey']
print(b)'''

#sub()--> used to substitue the charcter in the string
'''c=re.sub(r"maths","science",a) # output is map mat cat money cash code cap science mug dog donkey
print(c)'''

'''a="year 2026 month 11 date 2"
b=re.findall(r"\d+",a) # output is ['2026', '11', '2']--> prints only digits
print(b)
c=re.findall(r"\D+",a) # ouput is ['year ', ' month ', ' date '] ---> prints all non digits
print(c)'''



#meta charcaters-->Metacharacters have a unique meaning to the regex matching engine and vastly enhances the capability of the search
'''import re
s="codegnan1234"
match=re.search(r'[0-9][0-9][0-9]',s)
print(match)''' #o/p: <re.Match object; span=(8, 11), match='123'>

# . --> matches any character except a new line
# ^ --> matches at the starting of a string. compliments a character class
# $ --> matches at the end of the string
# * --> matches zero or more repetition. matches one or more characters
# ? --> matches zero or one repetition specifies non greedy version of +,*. crestes a names group.
# {} --> matches explicitly specified number of repetition
# [] --> specify a charcter class
# \ --> escapes a metacharacter of its special meaning. introduces a special charcater class
# | --> designates alteration
# () --> creates a group
# <> --> creates a named group

# . — Any Character, it prints in the list rather than printing in new line when \n is used
'''import re
text = "cat cot cut"
result = re.findall(r"c.t", text) #c.t --> c= finding character, t= find anu chracter
print(result)'''

'''import re
text = "cat\ncot\ncut"
result = re.findall(r".", text) #output is ['c', 'a', 't', 'c', 'o', 't', 'c', 'u', 't']
print(result)'''

'''import re
text = "cat\ncot\ncut" 
print(text) #output is cat
            #          cot
            #          cut'''

# ^ — Starting of String,also acts a complements

'''import re
text = "Python is easy"
result = re.findall(r"^Python", text) # output is ['python'] it is at the starting of the string
print(result)'''

'''import re
text = "I love Python"
result = re.findall(r"^Python", text) # output is [] becouse python is at the end
print(result)'''

'''import re
text = "this is Python class "
result = re.findall(r"^Python", text) # output is []
print(result)'''

'''import re
text = "apple123"
result = re.findall(r"[^0-9]", text) # ouput is ['a','p','p','l','e] it acts as a complimentary which means it gives output other than 0-9
print(result)'''

# $ — End of String

'''import re
text = "I love Python"
result = re.findall(r"Python$", text) # output is ['python']  becouse python is at the end
print(result)'''

'''import re
text = "Python is easy"
result = re.findall(r"Python$", text) # output is [] it is at the starting of the string
print(result)'''

'''import re
text = "this is Python class "
result = re.findall(r"Python$", text) # output is []
print(result)'''
# * — Zero or More Repetitions, means Match the preceding character zero or more times.

'''import re
text = "ct cat caat caaat dog"
result = re.findall(r"ca*t", text) # ouput is :['ct', 'cat', 'caat', 'caaat']
print(result)'''

#? — Zero or One Repetition,means Match the preceding character/pattern zero or one time.

'''import re
text = "color colour"
result = re.findall(r"colou?r", text)#u? u is optional (0 or 1 time)
print(result)'''


'''import re
text = "<b>Hello</b><b>World</b>"
print(re.findall(r"<b>.*</b>", text)) # output : ['<b>Hello</b><b>World</b>']

print(re.findall(r"<b>.*?</b>", text)) '''# ['<b>Hello</b>', '<b>World</b>']

# ?       → zero or one, Character is optional.
# *?      → non-greedy *,Matches as few characters as possible (0 or more).
#+?      → non-greedy +, Matches as few characters as possible (1 or more).
#??      → non-greedy ?, Matches zero characters if possible; otherwise one.

# {} — Specific Number of Repetitions, meaning specifies how many times something should repeat

'''import re
text = "cat caat caaat"
result = re.findall(r"ca{3}t", text) # o/p: ['caaat']
print(result)'''

'''text = "ct cat caat caaat caaaat"
result = re.findall(r"ca{2,4}t", text) # o/p: ['caat', 'caaat', 'caaaat'] It is give that are in range of 2, 4
print(result)'''

'''text = "cat caat caaat caaaat"
result = re.findall(r"ca{2,}t", text)# gives that have 2 or  more 
print(result)'''

# [] — Character Class, means specifies a set/range of characters, where usually one character is matched.

'''import re
text = "cat bat mat rat"
result = re.findall(r"[cbm]at", text) # o/p: ['cat', 'bat', 'mat']
print(result)'''

'''text = "cat bat hat mat"
result = re.findall(r"[a-z]at", text) # prints the same input text
print(result)'''

# \ — Escape / Special Character, means
#Backslash has two major uses.
# A. Escape a metacharacter means any character.
# Suppose you want to find an actual '.'

'''import re
text = "Hello. Python is easy."
result = re.findall(r"\.", text) # it matches by using word
print(result)
re.findall(r".", text)''' # . would match almost every character

# | — OR / Alternation
'''import re
text = "I like Python and Java"
result = re.findall(r"Python|Java", text) # it prints either python or java ['Python', 'Java']
print(result)'''

#() — Capturing Group,means groups multiple characters/patterns together.
'''import re
text = "abababab"
result = re.findall(r"(ab)+", text) # o/p: ['abababab']
print(result)'''

#<>
'''import re
text = "Name: Mastan"
result = re.search(r"Name: (?P<name>\w+)", text) # o/p: Mastan ?P<name> → give the group the name "name"
                                                 #       \w+     → match one or more word characters
print(result.group("name"))'''

# *       → 0 or more
# +       → 1 or more
# ?       → 0 or 1
# {n}     → exactly n
# {n,m}   → n to m


 






