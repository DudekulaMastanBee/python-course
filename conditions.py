#condition statements: 1. if 2. elif 3. else
#multiple ways of using that : if, if-else , if-elif-else, multiple-elif, multiple-if, nested-if
# using 4 operators are used in codnitions are :1. comparison, 2. membership, 3. logical 4. identify

#comparison operators---> <,>,<=,>=,!=,==

'''a=10
b=20
if a< b:
    print("true")'''

'''a=10
b=20
if a>b:
    print("true")'''

'''a=7
b=10
if a<=b :
    print("less")'''

'''a=2
b=4
if a>=b :
    print("true")'''


'''a=30
b=40
if a!=b :
    print("true")'''

'''a=5
b=10
if a==b:
    print("true")'''

'''a=int(input("a value:"))
b=int(input("b value:"))
if a<b :
    print("less")'''

'''a=int(input("a value:"))
if a !=7:
    print("not equal")'''

'''a="python"
if a!="java":
    print("not match")'''

#logical operators---> and , or, not

'''a=3
b=6
if a<b and b>a:
    print("true")'''

'''a=4
b=8
if a<=b and b>=a :
    print("true")'''

'''a=5
b=7
if a!=b and a==b :
    print("true")'''

'''a=9
b=12
if a<b or b>a :
    print("true")'''

'''a=12
b=14
if a<=b or a>=b :
    print("true")'''

'''a=int(input("a value:"))
b=int(input("b value:"))
if not a<b and b>a :
    print("less")'''

'''a=10
b=20
if not (a<b or a<b):
    print("less")'''

'''a="data science"
if not a!="python" :
    print("true")'''

#if condition by using identify operators ---> is, is not

'''a=4
if type(a) is int:
    print("it is int")'''

'''a=7
if type(a) is not int :
    print("true")'''

'''a="python"
b="java"
if a is b:
    print("true")'''

'''a="python"
b="java"
if a is not b:
    print("true")'''

# if condition by using membership operators ---> in, not in

'''a=2,3,4,5,6,7,8,9,10
if 10 in a :
    print("true")'''

'''a=2,3,4,5,6,7,8,9,10
if 20 in a:
    print("true")'''

'''a=2,3,4,5,6,7,8,9,10
if 20 not in a :
    print("true")'''

'''a=int(input("a value:"))
if 30 in a:
    print("true") '''#Error

'''a=[3,4,5,6,7,8,9,10,]
b=int(input("val:"))
if b in a:
    print("true")'''



#if - else

'''a=6
b=12
if a<b :
    print("less")
else :
    print("true")'''

'''a=6
b=12
if a==b :
    print("less")
else :
    print("true")'''

#logical -- and , or, not

'''a=6
b=12
if a<b and b>a :
    print("a is less")
else :
    print("b is more")'''

'''a=6
b=12
if a==b or a>b :
    print(" a and b are not same")
else :
    print("a is samller and not equals to b")'''

'''a=6
b=12
if not a<b :
    print("a is smaller")
else :
    print("b is larger")'''

#identify-- is, is not

'''a=6
if type(a) is int:
    print("a is int")
else :
    print("a is not int")'''

'''a=17
if type(a) is not int :
    print("a is not int")
else :
    print("a is int")'''

#membership---> in, not in

'''a=2,3,4,5,6,7,8,9,10
if 10 in a :
    print("yes")
else :
    print("no")'''

'''a=2,3,4,5,6,7,8,9,10
if 11 not in a :
    print("yes")
else :
    print("no")'''

#if-elif-else conditions by using comparision operators

'''a=3
b=6
if a<b:
    print("less")
elif b>a:
    print("Greater")
else :
    print("true")'''

'''a=3
b=6
if a==b:
    print("less")
elif b>a:
    print("greater")
else :
    print("true")'''

'''a=5
b=8
if a<b:
    print("less")
elif b>a:
    print("greater")
elif a!=b :
    print("not equal")
else :
    print("true")'''

#logical operators---> and, or, not

'''a=int(input())
b=int(input())
if a<b and b>a :
    print("less")
elif a<=b or b>=a :
    print("greater")
elif not a!=b :
    print("not equal")
else :
    print("true")'''

#identify operators--> is, is not

'''a=int(input())
b=int(input())
if type(a) is int:
    print("int type")
elif type(a) is not int:
    print("not int type")
else :
    print("true")'''

#membership operators--> in, not in

'''a=1,2,3,4,5,6,7,8,9,10
b=int(input())
if b in a :
    print("it is in a")
elif b not in a :
    print("it is not in a")
else :
    print("true")'''

#multiple - if conditions by using comparision

'''a=4
b=8
if a<b:
    print("less")
if b>a:
    print("greater")
if a!=b:
    print("Not_Equal")'''

#logical--> and, or, not

'''a=int(input())
b=int(inout())
if a<b and b>a :
    print("less")
if a<=b or a>=b :
    print("greater")
if not a!=b:
    print("not equal")'''

#identify --> is, is not
'''a=int(input())
b=float(input())
if type(a) is int :
    print("int")
if type(b) is not int :
    print("not int")'''

#membership -->in ,not in
'''a=1,2,3,4,5,6,7,8,9,10
b=int(input())
if b in a :
    print("presnt")
if b not in a:
    print("not present")'''

#nested-if conditions
'''a=5
b=10
if a<b :
    print("less")
    if b>a:
        print("greater")'''

'''a=12
b=15
if a==b :
    print("less")
    if b>a:
        print("greater")'''

'''a=5
b=10
if a<b :
    print("less")
    if b==a :
        print("greater")'''

'''a=30
b=40
if a<b :
    print("less")
    if b<a :
        print("greater")
    else :
        print("true")'''

'''a=6
b=12
if a>b :
    print("less")
    if b>a :
        print("greater")
else :
    print("true")'''

'''a=2
b=4
if a==b :
    print("less")
    if b<a:
        print("greater")
    else :
        print("true")
else :
    print("false")'''

'''a=5
b=10
if a<b:
    print("less")
    if b>a :
        print("greater")
    elif a!=b:
        print("not equal")
    else :
        print("false")'''

#task

#if -else :

#votes

'''age=int(input("Enter age"))
if age >=18 :
    print("Eligible for vote")
else :
    print("not eligible for vote")'''

#even or odd

'''a=int(input("enter a val:"))
if a%2==0 :
    print("even")
else :
    print("odd")'''

#leap year

'''year=int(input("enter year:"))
if year%4==0 :
    print("leap year")
else :
    print("not a leap year")'''

#guest code

'''name=input("enter name:")
if name=="mastanbee" :
    print("Welcome",name)
else :
    print("Welcome Guest")'''


'''name=["mastanbee","massu","mb","mc","md"]
a=input()
if a in name :
    print("Welcome",a)
else :
    print("Welcome guest")'''

#vowels

'''a=input()
b="aeiouAEIOU"
if a in b :
    print("Vowel")
else :
    print("Consonant")'''

#if-elif-else & multiple elif

#bakery

'''price=int(input())
if price==1200 :
    print("Red Velvet Cake")
elif price==1000:
    print("Choco almond Cake")
elif price==800 :
    print("Chocolate")
elif price==600:
    print("Butter")
else :
    print("Cake is not available")'''

#Pizza

'''name=input().upper()
if name=="BBQ PIZZA" :
    print(800)
elif name=="CRISPY CHICKEN PIZZA":
    print(600)
elif name=="PANNER PIZZA" :
    print(400)
elif name=="CORN PIZZA":
    print(300)
elif name=="FRENCH FRIES & COKE":
    print(200)'''

#nested -if & multiple if

'''age=int(input("Enter age:"))
marks=int(input("Enter marks:"))
atten=int(input("Enter attendence:"))
if age >=18 :
    print("Eligible for vote")
if marks >=80 :
    print("Eligible for scholarship")
if atten>=80 :
    print("Allow to write exams")'''

# social media login

u="mastanbee"
p="123456789"
username=input()
password=input()
'''if username== u :
    if password==p :
        print("login Sucessfull")
    else :
        print("Invalid credentials")
else :
    print("Invalid credentials")'''

'''if username==u and password== p:
    print("Login successfull")
else :
    print("Invalid credentials")'''

