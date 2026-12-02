#loops
#for,while,range,break,continue,pass

#for()--> it is a sequence iteration

#a=[10,20,30,40,50,60]
#print(a)
'''for i in a:
    print(i)'''

'''for i in a:
    print(a)'''

'''for i in a:
    print(i,end=" ")'''

'''a=[5,6,7,8,9,10]
for i in a :
    print(i)
print(type(a))
print(type(i))'''

'''a=(5,6,7,8,9,10)
for i in a :
    print(i)
print(type(a))
print(type(i))'''

'''a={5,6,7,8,9,10}
for i in a:
    print(i)
print(type(a))
print(type(i))'''

#a={"name":"massu","city":"vij","year":2026}
'''for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''for i in a.keys():
    print(i)
    print(type(a))
    print(type(i))'''

'''for i in a.values():
    print(i)
    print(type(a))
    print(type(i))'''

'''for i in a.items():
    print(i)
    print(type(a))
    print(type(i))'''

'''for i,j in a.items():
    print(i,j)'''


'''a=[3.5,4.5,6.5,7.5]
for i in a:
    print(i)
print(type(a))
print(type(i))'''

'''a=["python","java","dsa"]
for i in a :
    print(i)
print(type(a))
print(type(i))'''

'''a=[5+9j,3+7j]
for i in a :
    print(i)
print(type(a))
print(type(i))'''

'''a=[True,False]
for i in a :
    print(i)
print(type(a))
print(type(i))'''

#a=[3,4.5,"python",7+9j,True,False]
'''print(a)
print(type(a))'''

'''for i in a :
    print(i)
    print(type(a))
    print(type(i))'''

#task

#a=["vij","hyd","vzg"]
'''l=[]
for i in a :
    l.append(i.upper())
print(l)'''

'''for i in a :
    j=a.index(i)
    a[j]=i.upper()
print(a)'''

#while()--> continues iteration

'''a=10
while a>1 :
    print(a)'''

'''a=10
while a>1 :
    print(a)
    a=a-1'''

'''a=10
while a>=1 :
    print(a)
    a=a-1'''

'''a=10
while a>1 :
    a=a-1
print(a)'''

'''a=15
while a>1 :
    print(a)
    a+=1'''

#task
'''while True:
    name=input().upper()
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

'''while True:
    price=int(input())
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

#attedence traker
'''n=int(input("enter no of students:"))
pr=0
b=0
i=0'''
'''n1=n
while i< n1 and n>0 :
    print("student-",i+1,":",end=" ")
    k=input()
    if k=='p' :
        pr=pr+1
    elif k=='a' :
        b=b+1
    else :
        print("please enter valid input")
    i=i+1
    n=n-1
print(n1)
print(pr)
print(b)'''

'''for i in range(n) :
    print("student-",i+1,":",end=" ")
    k=input()
    if k=='p':
        pr=pr+1
    elif k=='a':
        b=b+1
    else :
        print("please enter valid input")
print(n)
print(pr)
print(b)'''

#range()-->the range function returns a sequence of number, starting from 0 by default and increments by one by one and stops before a specified number
#start-stop-step
'''for i in range(10):
    print(i)'''

'''for i in range(5,15):
    print(i)'''

#task
'''for i in range(0,20,2) :
    print(i,end=" ")
print()
for i in range(5,50,5):
    print(i,end=" ")
print()
for i in range(3,30,3):
    print(i,end=" ")'''

#students marks
'''while True:
    n=int(input("Enter marks:"))
    if n in range(91,101):
        print("Grade A")
    elif n in range(81,91) :
        print("Grade B")
    elif n in range(71,81):
        print("Grade c")
    elif n in range(51,71):
        print("Grade D")
    elif n in range(51) :
        print("Fail")'''
#differenece between break, continue, pass
# break --> the break statement is used to terminate the entire loop
# continue-->the continue statement is used to skips the current iteration and the rest of the code will continue
# pass-->it is an null statements,it does nothing but for syntax we need

#break
'''a=10
while a>1 :
    print(a)
    a=a-1
    if a==6 :
        break'''

'''a=20
while a>1 :
    a=a-1
    if a==6 :
        break
    print(a)'''

'''for i in ranger(25):
    if i==8 :
        break
    print(i)'''

'''a="python"
for i in a :
    if i=='h':
        break
    print(i)'''

#continue
'''a=30
while a>10 :
    a=a-1
    if a==20 :
        continue
    print(a)'''

'''for i in range(15):
    if i==10 :
        continue
    print(i)'''

'''a="python"
for i in a :
    if i=='y':
        continue
    print(i)'''

#pass
'''for i in range(10):
    if i==5:
        pass
    print(i)'''

'''a=20
while a>5 :
    print(a)
    a=a-1
    if a==10 :
        pass'''

'''for i in range(1,5) :
    for j in range(i) :
        print(i,end=" ")
    print()'''


        

