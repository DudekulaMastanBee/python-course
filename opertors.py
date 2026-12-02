Python 3.10.0 (tags/v3.10.0:b494f59, Oct  4 2021, 19:00:18) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# Operators
# arthematric
a=2
b=4
print(a+b)
6
print(a-b)
-2
print(a*b)
8
print(a//b)
0
print(a/b)
0.5
print(a**b)
16
print(a%b)
2


# Assignment
a5
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a5
NameError: name 'a5' is not defined. Did you mean: 'a'?
a=5
b=9
print(a+=b)
SyntaxError: invalid syntax
a+=b
a
14
a-=b
a
5
a*=b
a
45
a//=4
a
11
a/=4
a
2.75
a**=4
a
57.19140625
a%=4
a
1.19140625

b+=a
b
10.19140625
b-=a
a
1.19140625
b
9.0
b*=a
b
10.72265625
b//=4
b
2.0
b/=4
b
0.5
b**=4
b
0.0625
b%=6
b
0.0625

# Comparison
a=6
b=8
a<b
True
a>b
False
b<a
False
b>a
True
a!=b
True
a<=b
True
a>=b
False
a==b
False
a=5
b=5
a==b
True

#Logical
a=10
b=30
a and b
30
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False
a<b or b>a
True
a<=b or b>=a
True
a!=b or a==b
True
not a
False
not 0
True
not b
False
not 1
False
not " "
False
not ""
True

# Identify
a=3
type(a) is int
True
type(a) is not int
False
type(a) is float
False
type(a) is not str
True
b=5.0
a is b
False
b=5
a is b
False
b=3
a is b
True
a=3.0
type(a) is float
True
type(a) is not float
False
a="Name"
type(a) is str
True
type(a) is not str
False
a=1
+
a=1+2j
type(a) is complex
True
type(a) is not complex
False
a=True
type(a) is bool
True
type(a) is not bool
False

# Membership
a=1,2,3,4,5,6,7,8,9,10
9 in a
True
9 not in a
False
100 in a
False
100 not in a
True
type(a)
<class 'tuple'>
type(a) in tuple,int
Traceback (most recent call last):
  File "<pyshell#115>", line 1, in <module>
    type(a) in tuple,int
TypeError: argument of type 'type' is not iterable
a=5
type(a) in int,float
Traceback (most recent call last):
  File "<pyshell#117>", line 1, in <module>
    type(a) in int,float
TypeError: argument of type 'type' is not iterable
a=5
b=5
a and b
5
a & b
5
a=3
b=6
a & b
2
bin(3)
'0b11'
bin(6)
'0b110'
a | b
7
~a
-4
a=5
b=7
a|b
7
# ~5=-(x+1)=-
# ~x=-(x+1)
#~-x=(x-1)
a=10
~a
-11
~a
-11
a=-11
~a
10
a=3
b=5
a ^ b
6
a=8
b=10
a^b
2
a<<2
32
a >> 2
2
# left shift=a*2n
#right shift a/2n
a>>4
0
a>>5
0
a=9
a>>3
1
