# fibnocci series : 0,1,1,2,3,5,8,....

#using generator

'''def fib(n) : # this is using generator so we have to use yeild the purpose yield is to return the values without the termination 
    a=0 # assume first number i.e a=0
    b=1 # assume second number i.e b=1
    while a <=n : #  while loop ni iterate cheyyali manani ikkada print chesthundhi a prathi sari second value anadhi update avvali 
        yield a # print a
        a,b=b,a+b # a loki b ni send chesa and b loki formula answer kavali akdaa antaa first+second number kadha anta a+b ani kadhaa 
n=int(input())
print(*fib(n))'''

#using recurssion
'''def fib(n) :
    if n==0 or n==1 :
        return n
    else :
        return fib(n-1)+fib(n-2)
n=int(input())
for i in range(n):
    print(fib(i),end=" ")'''

# palindrome : eg: mam, 121,...

'''def palin(s) :
    if s==s[::-1] :
        return True
    else :
        return False
s=input()
print(palin(s))'''

'''def palin(s) :
    flag=False
    k=len(s)
    for i in range(k-1,-1,-1):# 3 2
        if s[i]==s[k-i-1]: # m 3-3=0 m a 2-3
            flag=True
        else :
            flag=False
    if flag :
        return True
    else :
        return False
s=input()
print(palin(s))'''

# anagrams eg : silent and listen have same number alaphabets

'''def anagram(s1,s2) :
    if "".join(sorted(s1))=="".join(sorted(s2)) :
        return True
    else :
        return False
s1=input()
s2=input()
print(anagram(s1,s2))'''

#armstrong eg : 153 --> 1^3 + 5 ^3 +3^3 == 153

'''def armstrong(n1):
    temp=n1
    l=[]
    c=0
    while n1 !=0:
        rem=n1%10
        c=c+1
        n1=n1//10
        l.append(rem)
    s=0
    for i in  l :
        s=s+i**c
    if s==temp:
        return True
    else :
        return False
n1=int(input())
print(armstrong(n1))'''



'''0,1,1,2,3,5,....
so here assume a=0
b=1
and how to get 3 rd number means 0+1=1
4th number == 3rd number+ 2nd number = 1+1=2
5th number == 4th number+3rd number= 2+1=3
like this the series will continue..'''

# reverse of a number :
'''def revnum(n1) :
    n=0
    while n1!=0 :
        rem=n1%10
        n=n*10+rem
        n1=n1//10
    return n
n=int(input())
print(revnum(n))'''

#perfect squares :

'''n=int(input("enter:"))0
for i in range(1,n+1) :
    if i*i==n :
        print("Perfect square")
        break
else:
    print("not a perfect square")'''
        
    

# list comphresion

#print the numbers of the squares and those must be divisible by 3

#using list comphresion
'''n=int(input())
l=[x for x in range(1,n+1) if x**2 %3==0]
print(l)'''

# using lambda function
'''n=int(input())
x=list(filter(lambda x: x**2%3==0,range(1,n+1)))
print(x)'''

# Patterns

#square pattern
'''* * * *
* * * *
* * * *'''

'''n=int(input())
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print()'''

'''1 2 3
1 2 3'''

'''n=int(input())
for i in range(n):
    for j in range(n):
        print(j+1,end=" ")
    print()'''

'''1 1 1
2 2 2'''

'''n=int(input())
for i in range(n):
    for j in range(n):
        print(i+1,end=" ")
    print()'''

'''1 2 3

4 5 6

7 8 9'''

'''n=int(input())
k=1
for i in range(n):
    for j in range(n):
        print(k,end=" ")
        k=k+1
    print()'''

'''1 4 9 16 
25 36 49 64 
81 100 121 144 
169 196 225 256'''

'''n=int(input())
k=1
for i in range(n) :
    for j in range(n):
        print(k**2,end=" ")
        k=k+1
    print()'''

#multiplication grid

'''1 2 3
2 4 6
3 6 9'''

'''n=int(input())
for i in range(1,n+1):
    for j in range(1,n+1) :
        print(i*j,end=" ")
    print()'''

# check board pattern

'''0 1 0
1 0 1
0 1 0'''

'''n=int(input())
for i in range(n) :
    for j in range(n) :
        print((i+j)%2,end=" ")
    print()'''

# charcter pattern

'''A A A
B B B
C C C'''

'''n=int(input())
ch=ord('A')
for i in range(n) :
    for j in range(n) :
        print(chr(ch),end=" ")
    ch=ch+1
    print()'''

'''A B C
D E F
G H I'''

'''n=int(input())
ch=ord('A')
for i in range(n) :
    for j in range(n) :
        print(chr(ch),end=" ")
        ch=ch+1
    print()'''

'''(0,0) (0,1) (0,2)
(1,0) (1,1) (1,2)'''

'''n=int(input())
for i in range(n):
    for j in range(n):
        print(f"({i},{j})",end=" ")
    print()'''

#even odd
'''E O E
O E O
E O E'''

'''n=int(input())
k=0
for i in range(n) :
    for j in range(n):
        if k%2==0 :
            print("E",end=" ")
        else :
        j    print("O",end=" ")
        k=k+1
    print()'''

#count down pattern
'''5 4 3
2 1 0'''

'''n=int(input())
num=n
for i in range(n) :
    for j in range(n):
        print(num,end=" ")
        num=num-1
    print()'''

# hallow pattern

'''
* * * *
*     *
*     *
* * * *'''

'''n=int(input())
for i in range(n):
    if i==0 or i==n-1 :
        print("*"*n,end=" ")
    else :
        print("*"+" "*(n-2)+"*",end=" ")
    print()'''

'''
1 2 3 4
1     4
1     4
1 2 3 4'''

'''n=int(input())
for i in range(n) :
    if i==0 or i==n-1 :
        for j in range(n):
            print(j+1,end=" ")
        print()
    else :
        for j in range(n):
            if j==0 or j==n-1 :
                print(j+1,end=" ")
            else :
                print(" ",end=" ")
        print()'''

# pascals Triangle

#seperate even or odd numbers from the list
'''num=list(map(int,input().split(" ")))
even=[]
odd=[]
for i in num :
    if i%2==0 :
        even.append(i)
    else :
        odd.append(i)
print("even:",even)
print("odd:",odd)'''

#count the vowels and consonants
'''s=input()
v=0
c=0
s=s.lower()
for i in s :
    if i.isalpha():
        if i in 'aeiou':
            v=v+1
        else :
            c=c+1
    else :
        pass
print("vowels:",v)
print("consonats:",c)'''

# swap dictionary values


# lambda function
#first charcter udsing lambda function
'''l=list(map(str,input().split(" ")))
x=list(map(lambda l : l[0],l))
print(x)'''

'''l=list(map(str,input().split(" ")))
x=lambda i:l[0]
print(x(0))'''

# count common characters in strings
'''
s1=input()
s2=input()
c=0
for i in s1  :
    if i in s2 :
        s2.replace(i," ")
        c=c+1
print("count:",c)'''

#prime number or not
'''n=int(input("enter:"))
flag=n>1
for i in range(2,int(n**0.5)+1) :
    if n%i==0 :
        flag=False
        break
print(flag)'''

#factorial using recurssion
'''def fact(n) :
    if n==1 or n==2  :
        return n
    else :
        return n*fact(n-1)
n=int(input())
print(fact(n))'''

#using loops
'''n=int(input())
fact=1
while n!=0 :
    if n==1 :
        fact=fact*1
        break
    else :
        fact=fact*n
        n=n-1
print(fact)'''

#frequency of each number
'''l=list(map(str,input().split(" ")))
d={}
for i in range(len(l)) :
    if l[i] not in d:
        d[l[i]]=l.count(l[i])
print(d)'''

#remove duplictaes from list
'''l=list(map(int,input().split(" ")))
d={}
for i in l:
    if i not in d :
        d[i]="none"
print(list(d.keys()))'''

# using fromkeys

'''l = list(map(int, input().split(" ")))
x = lambda a: list(dict.fromkeys(a))
print(x(l))'''

# sort a dict by values
'''m={"m":20,"a":90,"t":10}
res=dict(sorted(m.items(), key=lambda i : i[1]))
print(res)'''

#OOPS :
class student():
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def print1(self) :
        print("name:",self.name)
        print("age:",self.age)
obj=student("massu",22)
obj.print1()
    
        
        
            

















        
        
        
        
        

