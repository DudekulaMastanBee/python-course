Python 3.10.0 (tags/v3.10.0:b494f59, Oct  4 2021, 19:00:18) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#list[]---> Collection of heterogenous elements
a=[3,9.8,"python",4+9j,True,False]
print(a)
[3, 9.8, 'python', (4+9j), True, False]
type(a)
<class 'list'>
b=9.8
type(b)
<class 'float'>
b=[9.8]
type(b)
<class 'list'>

#append()
a=["python","java","c"]
a.append("c++")
a
['python', 'java', 'c', 'c++']
a.append("ai","ml")
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.append("ai","ml")
TypeError: list.append() takes exactly one argument (2 given)
a.append(["ai","ml"])
a
['python', 'java', 'c', 'c++', ['ai', 'ml']]

#extend()
a=["ds","ai"]
a.extend(["c","c++"])
a
['ds', 'ai', 'c', 'c++']
a.extend("c")
a
['ds', 'ai', 'c', 'c++', 'c']
a.extend("python","java")
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    a.extend("python","java")
TypeError: list.extend() takes exactly one argument (2 given)

#insert()--> at particular Position
a=["python","ds","ai"]
a.insert(1,"java")
a
['python', 'java', 'ds', 'ai']
a.insert(-1,"ml")
a
['python', 'java', 'ds', 'ml', 'ai']
a.insert(0,"oops")
a
['oops', 'python', 'java', 'ds', 'ml', 'ai']

#index()
b=["hyd","gnt","vij"]
b.index("gnt")
1
b.index("vij")
2

#copy()
b.copy()
['hyd', 'gnt', 'vij']
a=b=["hyd","gnt","vij"]
a
['hyd', 'gnt', 'vij']
c=b.copy()
c
['hyd', 'gnt', 'vij']

#sort()
a=["manago
   
SyntaxError: unterminated string literal (detected at line 1)
a=["manago","apple","grapes","banana"]
   
a.sort()
   
a
   
['apple', 'banana', 'grapes', 'manago']
b=[7,2,3,4,1,0,20,13,25,0,30]
   
b.sort()
   
b
   
[0, 0, 1, 2, 3, 4, 7, 13, 20, 25, 30]
a=["grapes","Mango","Apple","berry","Banana"]
   
a.sort()
   
a
   
['Apple', 'Banana', 'Mango', 'berry', 'grapes']
b=["Kiwi","apple","Banana","berry","dragon","Grapes"]
   
b.sort()
   
b
   
['Banana', 'Grapes', 'Kiwi', 'apple', 'berry', 'dragon']
b=["a
   
SyntaxError: unterminated string literal (detected at line 1)

#reverse()
   
a=["black","white","red","blue
   
SyntaxError: unterminated string literal (detected at line 1)
a=["black","white","red","blue"]
   
a.reverse()
   
a
   
['blue', 'red', 'white', 'black']
b=[1,2,3,4,5,6,7,8]
   
b.reverse()
   
b
   
[8, 7, 6, 5, 4, 3, 2, 1]

#pop()
   
a=["java","ds","ai"]
   
a.pop()
   
'ai'
a
   
['java', 'ds']
a.pop("java")
   
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    a.pop("java")
TypeError: 'str' object cannot be interpreted as an integer
a.pop(0)
   
'java'

#remove()
   
a.remove("ds")
   
a
   
[]

#clear()
   
b=["chair","table"]
   
b.clear()
   
b
   
[]
b.append("Massu")
   
b
   
['Massu']
c=[]
   
c.append("massu")
   
c
   
['massu']

#len()
   
a=["hi","hello"]
   
len(a)
   
2
b="hello"
   
len(b)
   
5
b=["hello"]
   
len(b)
   
1

#count()
   
a.count("hii")
   
0
a.count("hi")
   
1
