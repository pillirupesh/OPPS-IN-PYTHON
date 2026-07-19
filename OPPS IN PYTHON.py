#------------------------------------------------------------------------------OPPS IN PYTHON-------------------------------------------------------------------------------------------
#OPPS Syntax
'''class classname():
    name="pooja"
    age=26
    place="vij"
    def hi(hello):
        print("Statement.........................")
obj=classname
print(dir(obj))
obj.hi()'''


'''class classname():
    name="pooja"
    age=26
    place="vij"
    def hi(hello):
        print("hello.name,hello.age,hello.place")
a=classname()
print(dir(a))
a.hi()'''


'''#object instantiation
class hi():
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=hi()
b=hi()
print(dir(a))
print(dir(b))
a.data("Rupesh","21","vij")
b.data("PR",22,"vij")
a.display()
b.display()'''


'''class hi():
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=hi(input("name:"),int(input("age:")),input("place:"))
print(dir(a))
a.display()'''



#Differents between _ and __

'''class hi():
    def __init__(self):
        self.name="Rupesh"
        self._email="pillirupesh999@gmail.com"
        self.__salary=100000
a=hi()
print(dir(a))
print(a.name)
print(a._email)
#print(a.__salary) #error
print(a._hi__salary)'''


'''class hi():
    def __init__(self):
        self.name="Rupesh"
        self._email="pillirupesh999@gmail.com"
        self.__salary=100000
a=hi()
print(dir(a))
print(a.name)
print(a._email)
#print(a.__salary) #error
print(a._hi__salary)
class hii():
    def __init__(selff):
        selff.name="Harsha"
        selff._email="Harsha999@gmail.com"
        selff.__salary=100000
b=hii()
print(b.name)
print(b._email)
print(b._hii__salary)'''

#polymorphism
#operator overloading
'''a=4;b=8
print(a+b)
print(a.__add__(b))
print(a.__add__(10))
print((9).__add__(b))
print(a.__sub__(1))
print(a.__mul__(5))
#print(a.__div__(2))  #ERROR
print(a.__eq__(4))
print(a.__pow__(2))
print(a.__le__(10))

print(a.__ge__(3))

a=[1,2,3,4,5,6,7,8];b=[5,6,7,8,9,10,11,12]
print(a.__add__(b))
print(a.__getitem__(4))
print(b.__getitem__(6))

a="python";b="course"
print(a.__add__(b))
print("code".__add__("gnan"))
a="anand";b="k"
print(a.__add__(" "+b).title())'''

#operator Overriding
'''class A:
    def __init__(self,a):
        self.a=a
    def __add__(self,value):
        return self.a*value.b
class B:
    def __init__(self,b):
        self.b=b
x=A(5)
y=B(5)
print(x+y)'''

#method over loading
'''class new():
    def sum(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            print ("the sum is",a+b+c)
        elif a!=None and b!=None:
            print("the product is",a*b)
        else:
            print("program ends..........")
x=new()
x.sum()
x.sum(4,3,6)
x.sum(5,2)'''

'''class new():
    def sum(self,a=3,b=4,c=5):
        if a!=3 and b!=6 and c==5:
            print ("the sum is",a+b+c)
        elif a==7 and b!=9:
            print("the product is",a*b)
        else:
            print("program ends..........")
x=new()
x.sum()'''


'''class Animal():
    def Speak(self):
        print("animal can make sounds")
class Dog():
    def Speak(self):
        print("dog can bite")
a=Animal()
b=Dog()
a.Speak()
b.Speak()'''

'''class Bike():
    def Speed(self):
        print("Average Bike can go 100 speed")
class Car():
    def Speed(self):
        print("Average car can go 150 speed")
a=Bike()
b=Car()
a.Speed()
b.Speed()'''




'''class RBI():
    cash=100000
    def available_cash(cls):
        print("available cash is",RBI.cash)
class SBI(RBI):#child 1
    pass
class HDFC(RBI):#child2
    cash=50000
    def new_cash(cls):
        print("new cash is",cls.cash+cls.cash)
        print("new cash is",cls.cash+SBI.cash)
a=HDFC()
a.available_cash()
a.new_cash()'''

'''class Father():
    Hight=5.7
    def parent1(self):
        print("Father higth:",Father.Hight)
class Mother():
    weight=68
    def parent2(self):
        print("Mother hight:",Mother.weight)
class Child(Father,Mother):
    Date="just born"
    def Kid(self):
        print("Child DOB:",Child.Date)
c=Child()
c.parent1()
c.parent2()
c.Kid()'''

#multi level inheritance
'''class GrandParents():
    def Land(self):
        print("GrandParants give a Land")
class Parents(GrandParents):
    def House(self):
        print("parents give a House")
class Child(Parents):
    def Car(self):
        print("Child got a car")
a=Child()
a.Land()
a.House()
a.Car()'''

#a highrarical is where one parent class is inherated by multiple childs classes
'''class employee():
    def company(self):
        print("pooja infotech")
class Trainer(employee):
    def Teaching(self):
        print("Teachs the coding")
class Doveloper(employee):
    def Develop(self):
        print("dovelope the code")
a=Trainer()
a.company()
a.Teaching()
b=Doveloper()
b.company()
b.Develop()'''

#Hybrid inhertince
'''class Person():
    def __init__(self):
        print("Details")
class Students(Person):
    def student(self):
        print("Students is studying")
class Teacher(Person):
    def teach(self):
        print("Teacher is teaching")
class Teacher_Assistant(Students,Teacher):
    def Assistent(self):
        print("Clarify the douts")
a=Teacher_Assistant()
a.student()
a.teach()
a.Assistent()'''

#super()
'''class parent():
    def __init__(self,name):
        self.name=name
        print("parent construtor")
class child(parent):
    def __init__(self,name,age):
        super().__init__(name)
        self.age=age
        print("child construtor")
a=child("Rupesh",21)
print(a.name)
print(a.age)'''


#encapsulation
'''class parent():
    publicdata=100
    def method1(self):
        print(self.publicdata)
class child(parent):
    def method2(self):
        print(self.publicdata)
a=child()
a.method1()
a.method2()'''

#Procted data
'''class parent():
    _procteddata=10
    def method1(self):
        print(self._procteddata)
class child(parent):
    def method2(self):
        print(self._procteddata)
a=child()
a.method1()
a.method2()'''

#private data
'''class parent():
    __privatedata=1000
    def method1(self):
        print(self.__privatedata)
class child(parent):
    def method2(self):
        print(self._parent__privatedata)
a=child()
a.method1()
a.method2()'''


#Abstraction:Hiding unnecessary information of the user is called Abstraction.
#Abstractclass: if a class contain one or more than when abstract Method than the class is abstract class


        
