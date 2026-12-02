Python 3.10.0 (tags/v3.10.0:b494f59, Oct  4 2021, 19:00:18) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#tuple()
a=(4,6.7,"pooja",8+9j,True,False)
a
(4, 6.7, 'pooja', (8+9j), True, False)
type(a)
<class 'tuple'>

#count()
a.count(8+9j)
1
a.count(4)
1

#index()
a.index(False)
5
a.index(True)
4

len()
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    len()
TypeError: len() takes exactly one argument (0 given)
#len()
len(a)
6
