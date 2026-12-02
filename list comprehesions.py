# list comprehension
a=["python","java","dsa"]
#["PYTHON","JAVA","DSA"]

#print(a.upper())

'''b=str(a)
print(b.upper())'''
'''for i in a:
    print(i.upper(),end=",")'''

#syntax
#a=[expr for in collection/range]

'''b=[i.upper() for i in a]
print(b)'''


#task
'''a=["hyd","vja","vzg"]
b=[i.title() for i in a]
print(b)'''



'''a=[1,3,4,5,6,8,12,13]
b=[i**2 for i in a]
print(b)'''

'''a=[1,3,4,5,6,8,12,13]
b=[i*i for i  in a]
print(b)'''

'''a=[1,3,4,5,6,8,12,13]
b=[pow(i,2) for i in a]
print(b)'''

'''a=[i for i in range(0,21)]
print(a)'''

#if-usage in list comprehension
'''a=[i for i in range (0,16) if i%2==0]
print(a)'''
#even
'''a=[i**2 for i in range(0,16) if i%2==0]
print(a)'''
#odd
'''a=[i**2 for i in range(0,16) if i% 2 != 0]
print(a)'''

'''a=["apple","grapes","kiwi","mango","dragon","berry"]
b=[i for i in a if "a" in i]
print(b)'''

'''a=["apple","grapes","kiwi","mango","dragon","berry"]
b=[i for i in a if "a" not in i]
print(b)'''

#no-elif usage in list comprehension

#if-else usage in list comprehension
'''a=[i**2  if i%2==0  else  i*5 for i in range(31)]
print(a)'''


'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(len(a))]
print(c)

c=[a[i]+b[i] for i in range(5)]
print(c)'''

#max(),min(),sum()
'''print(max(7,10,20,40,50,70))'''

'''print(min(7,10,20,40,50,70))'''
'''a=3,4,5,6,7,8,9
print(sum(a))

print(sum([7,10,20,40,50,70]))'''

#task using min,max and sum
#marks analysis report
'''students=int(input("enter the total no.of students:"))
data=[ ]
for i in range(1,students+1):
    marks=int(input(f" enter the marks of students{i}"))
    data.append(marks)
print("marks analysis report.....")
print("total no.of students", students)
print("highest marks",max(data))
print("lowest marks",min(data))
print("total marks",sum(data))
print("avg is",sum(data)/students)'''


