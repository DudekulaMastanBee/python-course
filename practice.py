#["python","john","japan","raj","raju"]
#["PythoN","JapaN",RajU"]
'''a=["python","john","japan","raj","raju"]
b=[]
for i in a[::2]:
    s=i[0].upper()+i[1:len(i)-1]+i[len(i)-1].upper()
    b.append(s)
print(b)

i=0
c=[]
while i < len(a) :
    k=a[i]
    s=k[0].upper()+ k[1:len(k)-1]+k[len(k)-1].upper()    
    i=i+2
    c.append(s)
print(c)'''

#pattern
'''for i in range(5) :
    for j in range(5,i,-1) :
        print(j,end=" ")
    print()'''

'''i=1
while i <= 5 :
    j=5
    while j >= i:
        print(j,end=" ")
        j=j-1
    i=i+1
    print()'''

#pattern
'''s="john"
for i in range(len(s)) :
    s1=s[i]+s[i+1:]+s[:i]
    print(s1)
print(s)'''

#n=[1,7]
#o/p:[1,8]
'''n=[1,7]
n[1]=n[1]+1
print(n)'''

'''n=[1,9,7]
n[2]=n[2]+1
print(n)'''

'''n=[9,9]
n1=""+str(n[0])+str(n[1])
n2=int(n1)+1
print(n2)
n3=str(n2)
l=[]
for i in n3 :
    l.append(int(i))
print(l)'''

n=[9,9]
l=[]
k=n[1]+1
if k>9 :
    l.append(k%10)
k1=n[0]+1
while k1 > 0:
    l.append(k1%10)
    k1=k1/10
print(l)
        
    



        
