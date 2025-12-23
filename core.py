# //////////////variable/////////////
# name = "prachi"
# age = 21
# pi = 3.14

# print(name,age,pi)

# ////////////data type//////////////
# a = 10
# b = 3.5
# c = "hello"
# d = True

# print(type(a), type(b), type(c), type(d))

# /////////operators/////////////////
# a = 10
# b = 3

# print(a+b, a-b, a*b, a/b, a%b)
# print(a > b, a == b)

# //////////input output///////////
# name = input ("enter name:")
# print("welcome", name)

# /////////type casting///////////
# a = int ("10")
# b = float ("3.14")
# c = str (123)

# print(a,b,c,)

# # /////////if else//////////////////
# num = int (input("enter number:"))

# if num > 0:
#     print("positive")
# elif num < 0:
#     print("negative")
# else:
#     print("zero")

# ///////////for loop////////////////
# for i in range (1,10):
#     print(i)

# //////////while loop//////////////
# count = 1
# while count <= 5:
#     print(count)
#     count +=1

# ///////loop controls (break)///////
# for i in range(10):
#     if i == 5:
#         break
#     print(i)

# ////////////continue/////////////
# for i in range(6):
#     if i == 3:
#         continue
#     print(i)

# //////////pass/////////////////
# for i in range(5):
    # pass

# ///////data structures///////////
# s = "hello python"
# print(s.upper())
# print(s.split())

# //////////lists//////////////
# fruits = ["apple", "banana", "mango"]
# print(fruits[0])
# fruits.append("orange")
# fruits.remove("banana")

# ////////tuples immutable/////////
# t = (1,2,3)
# print(t[0])

# ////////set unique values//////////
# s = {1,2,3,3}
# print(s)

# ////////dictionaries key-value////
# student = {"name": "prachi", "age": 22}
# print(student["name"])

# //////////function////////////
# def greet():
#     print("hello")
# greet()

# def add (a,b=5):
#     return a+b
# print(add(10))

# //////////fnction///////////////
# square = lambda x: x*x
# print(square(5))

# //////////recursion/////////////
# def fact (n):
#     if n == 0:
#         return 1
#     return n * fact(n-1)
# print(fact(5))

# ////////oop class/object//////////
# class student:
#     def info(self):
#         print("i am a student")
# s=student()
# s.info()

# //////////constrauctor/////////////
# class person:
#     def __init__(self,name):
#         self.name=name
# p=person("shubbhu")
# print(p.name)

# ////////////inheritance////////////
# class a:
#     def show(self):
#         print("a")
# class b(a):
#     pass
# b=b()
# b.show()

# /////////exception handling//////
# try:
#     x = 10/0
# except ZeroDivisionError:
#     print("connot divide by zero")
# finally:
#     print("Done")

my_list=[10,20,30,40]
my_tuple=tuple(my_list)
print(my_tuple)

