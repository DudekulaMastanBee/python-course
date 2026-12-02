Python 3.10.0 (tags/v3.10.0:b494f59, Oct  4 2021, 19:00:18) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#set
#set{}
a={3,4.6,"python",3+8j,True,False}
print(a)
{False, True, 3, 4.6, (3+8j), 'python'}
type(a)
<class 'set'>

#add()
a={1,2,3,4,5,6,7}
a.add(8)
a
{1, 2, 3, 4, 5, 6, 7, 8}

#issubset()
a={1,2,3,4,5,6}
b={5,6,7,8,9}
a.issubset(b)
False
b.issubset(a)
False
a={2,3,4,5,6,7,8}
b={4,5,6,7,8}
b.issubset(a)
True
a.issubset(b)
False

#issuperset()
a={1,2,3,4,5,6}
b={4,5,6}
a.issuperset(b)
True
b.issuperset(a)
False

a={1,2,3,4,5,6,7,5,4,2}
a
{1, 2, 3, 4, 5, 6, 7}

#union()
a={10,11,12,13,14,15}
b={14,15,16,17,18,19}
a.union(b)
{10, 11, 12, 13, 14, 15, 16, 17, 18, 19}
a
{10, 11, 12, 13, 14, 15}

#intersection()
a={4,5,6,7,8,9}
b={6,7,8,9,10,}
a.intersection(b)
{8, 9, 6, 7}

#update()
a={3,4,5,6,7}
b={6,7,8,9,10}
a.update(b)
a
{3, 4, 5, 6, 7, 8, 9, 10}
b
{6, 7, 8, 9, 10}
b.update(a)
b
{3, 4, 5, 6, 7, 8, 9, 10}
b
{3, 4, 5, 6, 7, 8, 9, 10}

#difference()
a={5,6,7,8,9,10}
b={8,9,10,11,12,13}
a.difference(b)
{5, 6, 7}
b.difference(a)
{11, 12, 13}

#symmetric_difference()
a={3,4,5,6,7,8}
b={5,6,7,8,9,10}
a.symmetric_differnece(b)
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    a.symmetric_differnece(b)
AttributeError: 'set' object has no attribute 'symmetric_differnece'. Did you mean: 'symmetric_difference'?
a.symmetric_difference(b)
{3, 4, 9, 10}

#difference_update()
a={4,5,6,7,8,9}
b={6,7,8,9,10,11}
a.difference_update(b)
a
{4, 5}
b.difference_update(a)
b
{6, 7, 8, 9, 10, 11}

#intersection_update
a={5,6,7,8,9,10,11}
b={9,10,11,12,13,14}
a.intersection_update(b)
a
{9, 10, 11}
b.intersection_update(a)
b
{9, 10, 11}

#symmetric_difference_update()
a={10,20,30,40,50}
b={30,40,50,60,70}
a.symmetric_difference_update(b)
a
{20, 70, 10, 60}
b.symmetric_difference_update(a)
b
{50, 20, 40, 10, 30}

#pop()--> removes random element
a={2,3,4,5,6,7}
a.pop()
2
a
{3, 4, 5, 6, 7}
a.pop(7)
Traceback (most recent call last):
  File "<pyshell#91>", line 1, in <module>
    a.pop(7)
TypeError: set.pop() takes no arguments (1 given)

#remove()
a.remove(5)
a
{3, 4, 6, 7}

#discard()
a.discar(3)
Traceback (most recent call last):
  File "<pyshell#98>", line 1, in <module>
    a.discar(3)
AttributeError: 'set' object has no attribute 'discar'. Did you mean: 'discard'?
a.discard(3)
a
{4, 6, 7}

#clear()
a={5,6,7,8,9,10}
a.clear()
a
set()

#copy()
a={4,5,6}
a.copy()
{4, 5, 6}

#add()
a.clear()
b=set()
a.add(60)
a
{60}
b.add(60)
b
{60}

#isdisjoint()
a={4,5,6,7,9}
b={1,2,3,10,11}
a.isdisjoint(b)
True
a.isdisjoint(a)
False

#len()
a={1,2,3,4,5,6}
len(a)
6
a.count(1)
Traceback (most recent call last):
  File "<pyshell#128>", line 1, in <module>
    a.count(1)
AttributeError: 'set' object has no attribute 'count'
a.index(5)
Traceback (most recent call last):
  File "<pyshell#129>", line 1, in <module>
    a.index(5)
AttributeError: 'set' object has no attribute 'index'
