#error handlings
#types of errors :
#1.syntax error --> compile error
#2.runtime error --> During execution time
#3.logical error --> error in logic, it can't be visible

#syntax error--> error seen in the complie time or complie file
'''for i in range(10) # missing : -> syntax error
print(i) # indentation missind -> syntax error
print(i '''# missing of ) -> syntax error

#runtime error --> error occured in the runtime or interpreter file
'''a=int(input("a val:"))
b=int(input("b val:")) # entering a value which is not a int creates a runtime error
print(a//b)''' # 10/0 -> zero division error

#logical error ---> error araised by the wrong logic
'''a=10
b=20
if a> b :
    print("true")''' # the output is empty becouse it is a logical error

#Exception Handling
#types of exceptions
#1.try --> Instruction from which we are expecting the exceptions
#2.except --> exceptions are raised in try blocks are will be handled by this block
#3.else --> optional,no-exceptions
#4.finally --> always displays

'''while True :
    a=int(input("a value:"))
    b=int(input("b value:"))
    try :
        c=a//b
        print(c)
    except :
        print("exception raised")
    else :
        print("no exception")
    finally :
        print("always displys")'''

# Printing the exception
'''try:
    a = int(input())

except Exception as e:
    print(type(e).__name__)'''


