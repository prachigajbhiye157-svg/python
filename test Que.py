# prachi=input("enter your name:")
# print("my name is:",prachi)
# print(len(prachi))
# print(max(prachi))
# print(min(prachi))
# print(type(prachi))
# print(id(prachi))                      //// output 6,r,a,<class'str'>///

# import string
# all_symbols=string.punctuation
# print(all_symbols)
# print(len(all_symbols))                  /// output 32 symbols///

# x=10
# y=20
# print(x%y)
# print(x//y)
# print(x**y)                                 /// output 10 0 100000000000///

# x=10
# y=20
# print(x==y)
# print(x!=y)
# print(x>y)                                    /// output false true false///

# x=10
# y=20
# z=30
# print(x<y) and (y>z)
# print(not+(x<y)) and (y>z)                         /// output true false///

# x=10
# y=20
# print(x is y)
# print(x==y)
# print(x is not y)                                      /// output false false true///

# x=10
# y=20
# print(x+y)                                               /// output 30///

# name="python"
# numbers=[1,2,3]
# x=10
# print(type(name))
# print(type(numbers))
# print(type(x))                                           /// output class 'str' 'list' 'int'///

# index..................................................................
# name = "prachi"
# # print(name[0])
# # # print(name[1])
# # print(name[5])
# print(name[-1])
# print(name[-2])

# fruits = ["apple","banana","cherry"]
# # print(fruits[0])
# # print(fruits[1])
# # print(fruits[2])
# print(fruits.index("banana"))

# slice.........................................................................
# name="prachi"
# print(name[0:4])

# numbers=[10,20,30,40,50]
# print(numbers[1:3])

# numbers=[1,2,3,4,5,6,]
# print(numbers[:2])

# name="prachi"
# print(name[-3:])

# name="python"
# print(name[::-1])

# range...............................................................................
# for i in range(10):
#     print(i)

# for i in range(2,8):
#     print(i)

# for i in range(1,10,2):
#     print(i)

# for i in range (10,0,-1):
#     print(i)

# numbers=list(range(5))
# print(numbers)

# data type methods (string methods)...................................................
# name = " prachi gajbhiye "
# print("Original String:",name)
# print("Upper case:",name.upper())
# print("Lower case:",name.lower())
# print("Title Case:",name.title())
# print("After strip():",name.strip())
# print("Replace:",name.replace("prachi","prachi"))
# print("Split:",name.split())
# print("Find 'a:",name.find('a'))
# print()

# List methods........................................................................
# nums=[10,20,30]
# print("Original List:",nums)
# nums.append(40)
# print("After append:",nums)
# nums.insert(1,15)
# print("After insert:",nums)
# nums.remove(30)
# print("After remove:",nums)
# nums.pop()
# print("After pop:",nums)
# nums.sort()
# print("After sort:",nums)
# nums.reverse()
# print("After reverse:",nums)
# print("Count of 10:",nums.count(10))
# print()

# Tuple methods.......................................................................
# t=(10,20,10,30)
# print("Tuple:",t)
# print("count of 10:",t.count(10))
# print("Index of 20:",t.index(20))
# print()

# Dictionary methods..................................................................
# student={"name":"prachi","age":22,"City":"Nagpur"}
# print("dect:",student)
# print("Keys:",student.keys())
# print("value:",student.keys())
# print("get name:",student.get("name"))

# set methods..........................................................................
# set1={1,2,3}
# set2={3,4,5}
# print("set1:",set1)
# print("set2:",set2)
# set1.add(6)
# print("After add:",set1)
# set1.remove(2)

# boolean methods.........................................................................
# a=True
# b=False
# print(type(a))
# x=5
# y=3
# print(x>y)
# print(x==y)

# None type methods........................................................................
# x=None
# print(x)
# print(type(x))
# result=None
# if 5>2:
#     result="Success"
# print(result)

# Continue methods..........................................................................
# for i in range(1,6):
#     if i ==3:
#         continue
#     print(i)

# Break methods...............................................................................
# for i in range(1,6):
#     if i ==3:
#         break
#     print(i)

# Pass methods.................................................................................
# for i in range(5):
#     if i ==3:
#         pass
#     else:
#         print(i)

# Function....................................................................................
# def greet():
#     print("Hello, Python!")
# greet()
# 
# funtion with parameters..............
# def add(a,b):
#     print(a+b)
# add(5,3)

# function with return value.................
# def multiply(a,b):
#     return a*b
# result=multiply(4,5)
# print(result)

# lambda function...................
# square=lambda x: x*x
# print(square(5))

# default argument function.........
# def welcome(name="User"):
#     print("Hello,",name)
# welcome()
# welcome("Prachi")

# function with multiple return value......
# def calc(a,b):
#     return a+b, a-b, a*b
# x,y,z=calc(10,5)
# print(x,y,z)

# relations.........................................................................................
# Association relation.......
# class Teacher:
#     def __init__(self,name):
#         self.name=name
# class school:
#     def __init__(self,name):
#         self.name=name
# Teacher=Teacher("Prachi")
# school=school("ABC school")
# print(f"{Teacher.name}teaches in {school.name}")

# inheritance relation........
# class parent:
#     def show(self):
#         print("This is parent class")
# class child(parent):
#     def display(self):
#         print("This is child class")
# obj=child()
# obj.show()
# obj.display()

# composition aggregation relation.....
# class Engine:
#     def start(self):
#         print("Engine started")
# class car:
#     def __init__(self):
#         self.engine=Engine()
#     def drive(self):
#         self.engine.start()
#         print("car is moving")
# c=car()
# c.drive()

# operators in data type..................................................................................
# numeric data type......
# a=10
# b=3
# print(a+b)
# print(a%b)
# print(a**b)

# string data type......
# name="python"
# print(name+"Rocks")
# print(name*3)
# print("P"in name)

# list/tuple/set.......
# nums=[1,2,3]
# print(nums*2)
# print(2 in nums)

# Boolean data type.......
# a=True
# b=False
# print(a and b)
# print(a or b)
# print(not a)

# none data type........
# x=None
# print(x is None)

# control statement..........................................................................................
# break statement.....
# for i in range(1,6):
#     if i ==3:
#         break
#     print(i)

# continue statement.....
# for i in range(1,6):
#     if i ==3:
#         continue
#     print(i)

# pass statement........
# for i in range(5):
#     pass

# if-else (for single-condition check)......................................................................
# age=22
# if age>=22:
#     print("you are single")
# else:
#     print("you are not single")

# number check.......
# num=5
# if num>0:
#     print("positive number")
# else:
#     print("negative number")

# if-elif-else (for multiple codition check)..................................................................
# marks=88
# if marks>=90:
#     print("grade A")
# elif marks>=88:
#     print("grabe B")
# elif marks>=50:
#     print("grade C")
# else:
#     print("fail")

# number check.......
# num=0
# if num>0:
#     print("Positive")
# elif num <0:
#     print("Nagative")
# else:
#     print("Zero")

# while loop..............................................................................................................
# i=1
# while i<=5:
#     print(i)
#     i=i+1

# decrement loop..........
# i=5
# while i>0:
#     print(i)
#     i-=1

# while True:
#     print("hello")

# whit break.......
# i=1
# while i<=10:
#     if i ==6:
#         break
#     print(i)
#     i+=1

# higher order function................................................................................................
# function as argument.......
# def greet():
#     return "Hello!"
# def display(func):
#     print(func())
# display(greet)

# function retruning another function....
# def outer():
#     def inner ():
#         return "This is inner function"
#     return inner
# fun=outer()
# print(fun())

# map function...........................................................................................................
