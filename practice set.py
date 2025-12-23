# num=int(input("enter a number:"))
# fact=1
# for i in range(1,num+1):
#     fact*=i
# print("factorial =",fact)

# num=int(input("enter a number:"))
# count=0
# n=num
# while n > 0:
#     count +=1
#     n //= 10
# print("total digits:",count)

# age=int(input("enter your age:"))
# if age <=22:
#     print("child")
# elif age <=24:
#     print("teenagar")
# elif age <=33:
#     print("adult")
# else:
#     print("senior citizen")

# s=input("enter a string: ")
# for ch in sorted(set(s)):
#     print(f"{ch}-{s.count(ch)}",end=",")

# ch=65
# for i in range(5,0,-1):
#     for j in range(i):
#         print(chr(ch),end="")
#         ch +=1   
#     print()

# num=int(input("enter number:"))
# if num > 1:
#     for i in range(2,num):
#         if num % i==0:
#             print("not prime")
#             break
#         else:
#             print("prime")
# else:
#     print("not prime")

# sports=
# ['cricket','football','tennis','football','hokey']
# print("football appears:",
# sports.count('football'))

# lst=[8,2,15,1,9]
# largest=smallest=lst[0]
# for i in lst:
#     if i > largest:
#         largest=i
#     if i < smallest:
#         smallest=i
# print("largest:",largest)
# print("smallest:",smallest)

# d={'math':80,'phy':90,'chem':60,'eng':70}
# min_key=min(d,key=d.get)
# print(min_key)

# l1=[10,20,30,40]
# l2=[330,40,50,60]
# common=list(set(l1)&set(l2))
# print(common)

# def fact(n):
#     if n ==11:
#         return 1
#     return n 
# print(fact(6))

# class power:
#     def pow(self,b,p):
#         result=1
#         for i in range(p):
#             result *=b
#         return result
# obj=power()
# print(obj.pow(2,5))

# lst=[85,7,90,88,91]
# is_prime=lambda x: all(x%i !=0 for i in range (2,x))
# primes=list(filter(is_prime,lst))
# print(primes)

# class BankAccount:
#     def __init__(self,acc_no,balance date,name):
#         self.acc_no=acc_no
#         self.balance= balance
#         self.date= date
#         self.name= name
#     def deposit(self,amt):
#         self.balance +=amt
#     def withdraw(self,amt):
#         self.balance -=amt
#     def check_balance(self):
#         print("Balance:",self.balance)
# b=BankAccount(101,5000,"01/01/2026","prachi")
# b.check_balance()

# lst=[2,4,6,8]
# result=list(map(lambda x: x*2,lst))
# print(result)

# s=input("enter string:")
# words=s.split()
# rev=" ".join(words[::-1])
# print(rev)

# data=[('apple',5),('banana',2),('cherry',8),('date',1)]
# sorted_data=sorted(data,key=lambda x: x[1])
# print(sorted_data)

# from datetime import date
# class Person:
#     def __init__(self,name,country,dob):
#         self.name=name
#         self.country=country
#         self.dob=dob
#     def age(self):
#         birth=int(self.dob.split("/")[-1])
#         return date.today().year-birth
# p=person("prachi gajbhiye","India","05/03/2004")
# print("name:",p.name)
# print("country:",p.country)
# print("DOB:",p.dob)
# print("age:",p.age())

# from abc import ABC, abstractmethod
# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass
#     @abstractmethod
#     def stop(self):
#         pass

# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def show_details(self):
#         print(f"name:{self.name},age:{self.age}")
# p1=person("prachi",22)
# p1.show_details()

# import math
# class circle:
#     def __init__(self,radius):
#         self.radius=radius
#     def area(self):
#         return math.pi*self.radius*self.radius
#     def circumference(self):
#         return 2 * math.pi*self.radius
# c=circle(5)
# print("area:",c.area())
# print("circumference:",c.circumference())

# class student:
#     school_name="SHSS"
#     def __init__(self,name,roll):
# #         self.name=name
# #         self.roll=roll
# #     def show(self):
# #         print(f"{self.name}({self.roll})-{student.school_name}")
# # s1=student("prachi",101)
# # s2=student("shubhuu",102)
# # s1.show()
# # s2.show()

# # class BankAccount:
# #     def __init__(self,owner,balance=0):
# #         self.owner=owner
# #         self.balance=balance
# #     def deposit(self,amount):
# #         self.balance +=amount
# #         print(f"Deposit:{amount},New Balance:{self.balance}")
# #     def withdraw(self,amount):
# #         if amount > self.balance:
# #             print("Insufficient funds!")
# # #         else:
# # #             self.balance -=amount
# # #             print(f"withdraw:{amount},remaining balance:{self.balance}")
# # #     def check_balance(self):
# # #         print(f"current balance:{self.balance}")
# # # acc=BankAccount("prachi",500)
# # # acc.deposit(200)
# # # acc.withdraw(100)
# # # acc.check_balance()

# # class employee:
# #     def __init__(self,name,salary):
# #         self.name=name
# #         self.salary=salary
# #     def get_tax(self):
# #         tax=self.salary*0.10
# #         return tax
# # e1=employee("prachi",50000)
# # print(f"employee:{e1.name},tax:{e1.get_tax()}")

# # class animal:
# #     def speak(self):
# #         print("i am animal")
# # class dog(animal):
# #     def speak(self):
# #         print("woof!")
# # class cat(animal):
# #     def speak(self):
# #         print("neow!")
# # a=animal()
# # d=dog()
# # c=cat()
# # a.speak()
# # d.speak()
# # c.speak()

# # class shoppingcart:
# #     def __init__(self):
# #         self.items={}
# #     def add_item(self.item,price):
# #         self.[item]=price
# #         print(f"added{item}-{price}")
# #     def remove_item(self.item):
# #         if item in self.items:
# #             del self.items[item]
# #             print(f"removed {item}")
# #         else:
# #             print(f"{item}not found in cart")
# #     def get_total(self):
# #         return sum(self.items.values())
# # cart=shoppingcart()
# # cart.add_item("shoes",1200)
# # cart.add_item("shirt",800)
# # cart.remove_item("shirt")
# # print("total:",cart.get_total())

# class Library:
#     def __init__(self):
#         self.books=[]
#     def add_book(self,title):
#         self.books.append(title)
#         print(f"Book '{title} added.")
#     def remove_book(self,title):
#         if title in self.books:
#             self.books.remove(title)
#             print(f"book'{title}'removed. ")
#         else:
#             print(f"book'{title}'not found.")
#     def display_books(self):
#         print("books in kibrary:",self.books)
# lib=Library()
# lib.add_book("python basics")
# lib.add_book("data structures")
# lib.display_books()
# lib.remove_book("python basics")
# lib.display_books()

# class math:
#     @staticmethod
#     def factorial(n):
#         result=1
#         for i in range(1,n+1):
#             result*=i
#         return result
#     @classmethod
#     def square(cls,x):
#         return x*x
# print("factorial(5):",math.factorial(5))
# print("square(4):",math.square(4))

# class teacher:
#     def teach(self):
#         print("teaching....")
# class student:
#     def study(self):
#         print("studying...")
# class teachingassistant(teacher,student):
#     def assist(self):
#         print("assisting teacher and helping student.")
# ta=teachingassistant()
# ta.teach()
# ta.study()
# ta.assist()

# class maxfinder:
#     def __init__(self,numbers):
#         self.numbers=numbers
#     def find_max(self):
#         if not self.numbers:
#             return None
#         return max(self.numbers)
# nums=[42,2,49,3]
# finder=maxfinder(nums)
# print("input:",nums)
# print("output:",finder.find_max())

# class lastdigitinwords:
#     digit_words=["zero","one","two","three","four","five","six","seven","eight","nine"]
#     def __init__(self,number):
#         self.number=number
#     def print_last_digit_word(self):
#         last_digit=abs(self.number)%10
#         print(self.digit_words[last_digit])
# num=123
# obj=lastdigitinwords(num)
# print("input:",num)
# print("output:",end=" ")
# obj.print_last_digit_word()

# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def calculate_average(self):
#         return sum(self.marks)/len(self.marks)
#     def determine_grade(self):
#         avg=self.calcualate_average()
#         if avg >=90:
#             return 'A+'
#         elif avg >=80:
#             return 'A'
#         elif avg >=70:
#             return 'B'
#         elif avg >=60:
#             return 'c'
#         elif avg >=50:
#             return 'D'
#         else:
#             return 'F'
#     def display_result(self):
#         grade=self.determine_grade()
#         print(f"{self.name} grade={grade}")
# marks=[85,78,90,91]
# student=student("joy",marks)
# student.display_result()

# from abc import ABC, abstractmethod
# class polygon(ABC):
#     @abstractmethod
#     def area(self):
#         pass
# class rectangle(polygon):
#     def __init__(self,lenght,width):
#         self.lenght=lenght
#         self.width=width
#     def area(self):
#         return self.lenght*self.width
# class triangle(polygon):
#     def __init__(self,base,height):
#         self.base=base
#         self.height=height
#     def area(self):
#         return 0.5*self.base*self.height
# rect=rectangle(20,10)
# tri=triangle(10,10)
# print("rectangle area:",rect.area())
# print("triangle area:",tri.area()) 

# class objectcounter:
#     count=0
#     def __init__(self):
#         objectcounter.count+=1
#     @classmethod
#     def display_count(cls):
#         print("number of objects-",cls.count)
# obj1=objectcounter()
# obj2=objectcounter()
# obj3=objectcounter()
# objectcounter.display_count()


         