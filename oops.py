#OOPS --> object-oriented programming System or structure
#-> A class contains attributes,variables and methods or functions that can manupilate the data
#-> A class is the blue print of an object
#-> A object is an initiation of a class
#-> Method are functions defined inside the body of the class

#4 pillars of oops
#1. polimorphism --> we have 4 types 1. operator overloading
#                                    2. operator over-riding
#                                    3. method overloading
#                                    4. method over-riding

#2. Inheritance---> we have 5 types 1. single inheritance
#                                   2. multiple inheritance
#                                   3. multi-level inheritance
#                                   4. hybrid inheritance
#                                   5. hierarchial inheritance
# super()

#3. Encaplustion ---> we have 3 types 1. public
#                                     2. __private
#                                     3. _protected

#4. Abstraction ---> we have 2 types 1. abstract class
#                                    2. abstract method


#oops syntax
'''class classname() :
    #attribue
    name="pooja"
    age=28
    place="vij"
    def fname(method_name):
        print("Statements.........")
a=classname()
print(dir(a))
a.fname()'''

#class declaration:
'''class Details ():
    name="pooja"
    age=28
    place="vij"
    def display(self):
        print(self.name)
        print(self.age)
        print(self.place)
a=Details()
print(dir(a)) # used to print the list files created when class is initialised
print(a.display())'''

#object instantiation
'''class details():
    def data(self,name,age,city):
        self.name=name
        self.age=age
        self.city=city
    def display(self):
        print(self.name)
        print(self.age)
        print(self.city)
a=details()
#print(dir(a))
a.data("massu",22,"gnt")
a.display()
b=details()
b.data("revathi",34,"vij")
b.display()
c=details()
c.data("pooja",31,"vij")
c.display()'''

#object intialization
'''class details() :
    #creating a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name)
        print(self.age)
        print(self.place)
a=details("pooja",28,"vij")
print(dir(a))
a.display()'''

'''class details() :
    def __init__(self):
        self.name=input()
        self.age=int(input())
        self.place=input()
    def display(self):
        print(self.name)
        print(self.age)
        print(self.place)
a=details()
a.display()'''





#diffe blw _ and __ # _ is used for public varaibles . __ is used for private variables
#when a user wants to create a variable with double leading underscore(__)our python interpreter treats it as a special variable to avoid name conflicts with methods and inner classes

'''class employee :
    def __init__(self) :
        self.name="Pooja"
        self._mailid="pooja@gmail.com"
        self.__salary=20000
a=employee()
print(dir(a))
print(a.name)
print(a._mailid)
#print(a.__salary)# error we cannot use directly
print(a._employee__salary)'''

'''class employee1 :
    def __init__(self) :
        self.name="massu"
        self._mailid="massu@gmail.com"
        self.__salary=90000
class employee2 :
    def __init__(self) :
        self.name="revathi"
        self._mailid="revathi@gmail.com"
        self.__salary=20000
a=employee1()
b=employee2()
print(dir(a))
print(dir(b))
print(a.name)
print(a._mailid)
#print(a.__salary)
print(a._employee1__salary)

print(b.name)
print(b._mailid)
#print(b.__salary)
print(b._employee2__salary)'''

#polymorphism---> one in many forms means one function can be in used in different ways 
#operator overloading-->same operators but different behavouir
'''a=2;b=5
print(a+b)
print(a.__add__(b))
print(a.__add__(10))
print(a.__sub__(1))
print(a.__mul__(3))
#print(a.__div__(10)) #error becouse there is no div function
print(a.__pow__(2))
print(a.__le__(1))
print(a.__ge__(0))
a=[1,2,3,4,5];b=[5,6,7,8,9,10]
print(a+b)
print(a.__add__(b))
print(a.__getitem__(3)) # 4
print(b.__getitem__(5)) # 10
a="code";b="gnan"
print(a+b)
a="python";b="course"
print(a.__add__(" "+b).title())
print("pooja".__add__(" "+"ch").title())'''

#operator overriding
'''class A():
    def __init__(self,a) :
        self.a=a
    def __add__(self,val): # val is an temporary variable like self
        return self.a*val.b
class B() :
    def __init__(self,b):
        self.b=b
x=A(10)
y=B(4)
print(x+y)
#print(x-y)''' # error becouse we used __add__ only so we have to use + only this is called overriding

#method overloading # same function but different parameters
'''class new() :
    def sum(self,a=None,b=None,c=None) :
        if a!=None and b!=None and c!=None :
            print("the sum is",a+b+c)
        elif a!=None and b!=None :
            print("The prod is",a*b)
        else :
            print("Programs end.....")
x=new()
x.sum()
x.sum(2,3,4)
x.sum(2,4)'''

'''class new() :
    def sum(self,a,b,c) :
        if a!=b and b!=c and c!=a and type(a)==int and type(b)==int and type(c)==int:
            print("the sum is",a+b+c)
        elif a==b and b==c:
            print("The prod is",a*b*c)
        else :
            print("Programs end.....")
x=new()
x.sum(1,2,3)
x.sum(2,2,2)
x.sum("python","codegnan","placements")'''

#method override
'''class animal() :
    def speak(self) :
        print("animals makes sounds")
class dog() :
    def speak(self) :
        print("Dogs bark")
a=animal()
b=dog()
a.speak()
b.speak()'''

'''class car() :
    def vehical(self) :
        print("Car has 4 wheels")
class bike() :
    def vehical(self) :
        print("bike have 2 wheels")
a=car()
b=bike()
a.vehical()
b.vehical()'''

#inheritance ---> inheriting the properties or methods from parent class to child class
#single inheritance ---> single parent class, single child class

'''class RBI():
    cash=100000
    def available_cash(cls) :
        print("avaialble cash:",cls.cash)
        print("available cash:",RBI.cash)
class SBI(RBI): #child -2
    pass        # it is an pace holder without pass it raises error
class HDFC(RBI):
    cash=50000
    def new_cash(cls):
        print("new cash:",cls.cash+cls.cash)
        print("new cash from RBI:",RBI.cash+cls.cash)
a=HDFC()
a.available_cash()
a.new_cash()'''

#mutliple inheritenace

'''class father() :
    height=5.3
    def Height(self):
        print("Height is :",self.height)
        print("Height is :",father.height)# by using class
class mother():
    weight=50
    def Weight(self):
        print("Weight is :",self.weight)
        print("weight is :",mother.weight)# by using class
class kid(father,mother) :
    dob="26-05-04"
    def Dateofbirth(self):
        print("DOB is:",self.dob)
        print("DOB is:",kid.dob)
        print("Mother weight:",mother.weight) # by using inheritance
        print("father height is:",father.height) # by using inheritance
a=kid()
a.Dateofbirth()
a.Weight()
a.Height()'''

#multi-level inheritance

'''class grand_parent() :
    def land(self):
        print("My garnd parents land is: 10 acres")
class parent(grand_parent):
    def house (self):
        print("my parent is having house")
class child(parent) :
    def car(self):
        print("I am having a car")
a=child()
a.car()
a.house()
a.land()'''

#hierachial --> one parent class is inherited by multiple child classes

#employee--> company --> name
#Trainer--> teaching -->___
#Developer --> devlop--->____
'''class employee() :
    def company(self):
        print("company name is codegnan")
class trainer(employee) :
    def teach(self):
        print("Trainer teaches the coding language")
class developer(employee) :
    def develop(self) :
        print("Developer develops code")
a=developer()
b=trainer()
a.company()
b.company()
b.teach()
a.develop()'''

#hybrid ---> it means combination of both hierachial and multiple inheritance

'''class person() :
    def details(self):
        print("My name is massu")
class student(person):
    def learn(self):
        print("learning python")
class trainer(person) :
    def teach(self):
        print("teaches coding")
class program_manager(student,trainer) :
    def manager(self):
        print("monitors both students and trainer")
a=program_manager()
a.manager()
a.teach()
a.learn()
a.details()'''

#super function ---> used to get the parent attribute to the child attribute

'''class parent():
    def __init__(self,name) :
        self.name=name
        print("parent constructor")
class child(parent) :
    def __init__(self,name,age):
        super().__init__(name)
        self.age=age
        print("child constructor")
obj=child("pooja",28)
print(obj.name)
print(obj.age)'''


#encapsulation---> we can combine multiple units into single unit
#private(__), protected(_),public

#public
'''class A() :
    publicdata=10
    def method1(self):
        print(self.publicdata)
class B(A):
    def method2(self):
        print(self.publicdata)
obj=B()
obj.method1()
obj.method2()
print(obj.publicdata)'''

#_protecteddata

'''class A():
    _protecteddata="100"
    def method1(self) :
        print(self._protecteddata)
class B(A):
    def method2(self) :
        print(self._protecteddata)
obj=B()
obj.method1()
obj.method2()
print(obj._protecteddata)'''

#__privatedata

'''class A():
    __privatedata="massu"
    def method1(self):
        print(self.__privatedata)
class B(A):
    def method2(self):
        print(self._A__privatedata)
obj=B()
obj.method1()
obj.method2()
print(obj._A__privatedata)'''

#abstraction--> hidding the unncessary information from user is called abstraction
#abstarct class, abstarct methods
#abstract class --> one or more abstract methods is called abstract class
#abstract method--> a method is declared without implementation is called abstract method

'''class A():
    def method1(self):
        pass
obj=A()
obj.method1()'''

'''class A():
    def method1(self):
        print("data")
obj=A()
obj.method1()'''

'''from abc import ABC,abstractmethod #ABC is an class name, abstractmethos is an methodname
class A() :
    @abstractmethod
    def method1(self):
        print("hello python")
obj=A()
obj.method1()'''


'''from abc import ABC,abstractmethod #ABC is an class name, abstractmethod is an methodname
class A(ABC) :
    @abstractmethod
    def method1(self):
        print("hello python")
obj=A()
obj.method1()''' # error because there must be more than 1 abstractmethod for a abstract class

'''from abc import ABC, abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        pass
    def method2(self):
        print("method2 is implemented")
    @abstractmethod
    def method3(Self):
        pass
class B(A):
    def method1(Self):
        print("Method1 is implemented")
    def method3(self):
        print("method3 is implemented")
abj=B()
abj.method1()
abj.method2()
abj.method3()'''





