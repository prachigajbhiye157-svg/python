# d= {'x':10,'y':20,'z':30}
# print(d.get('x'))
# print(d.get('xyz','prachi'))
# print(d.keys())
# print(d.values())
# print(d.items())

# x = 'language'
# print(x)

# x='a'
# y='b'
# print(x==y)

# s1 = {1, 2, 3}
# s2 = {2, 3, 4}
# print(s1.difference(s2))
# print(s1, s2)

# print(s1.difference(s2))
# print(s1, s2)
# print(s1.symmetric_difference(s2))
# s1. symmetric_difference_update(s2)
# print(s1)
# print(s1.isdisjoint(s2))

# s1,s2={1,2,3,4,5},{4,5,6,7,8}
# print(s1.issuperset(s2))
# print(s1.issubset(s2))
# print(s1.isdisjoint(s2))

# s={10,20,30,'python','java'}
# s.add(50)
# print(s)
# s.update([2,4,6])
# print(s)
# s.update(['python'])
# print(s)
# s.remove('python')
# s.discard('python')
# print(s)
# print(s.pop())
# print(s)

# //////////////////////////////////////////////// day 2 //////////////////////////////////////////////////////////////////////

# x= True
# print(x)
# print(type(x))

# x= None
# print(x)
# print(type(x))

# x= range
# print(x)
# print(type(x))

# x=10
# print(x)
# print(type(x))

# import sys
# x=int()
# x=float()
# x=str()
# x=list()
# tuple()
# x=set()
# x=dict()
# x=complex()
# x=frozenset()
# y=sys.getsizeof(x)
# print(y)

# ///////////////////////////////////////////////////////// day 3 //////////////////////////////////////////////////////

# x=input ("element your name:")
# print("my name is :" , x)
# print(len(x))
# print(max(x))
# print(min(x))
# print(type(x))
# print(id(x))
# print(sum(x))
# x=10
# x=20
# print(type(x+4))
# print(type(x-4))
# print(type(x/4))
# x=10
# y=20
# print(x%y)
# print(x//y)
# print(x**y)
# x=10
# x=10
# print(id(x))
# print(id(x))
# x=10
# y=20
# z=30
# print(x<y) and (y>z)
# print(not(x<y)) and (y>z)

# ///////////////////////////////////////////////////// day 4 ////////////////////////////////////////////////////////////

# x= eval (input("Enter any value"))
# if isinstance (x,object):
#     print("user gives integar value")

# x=int (input("Enter gives integar value"))
# if x%2==0:
#     print("gives value is evan")
# print("Thanks for visit")

#  age=18
# if age >=18:
#     print("you are an adult.")
# else:
#     print("you are not anadult.")

# ///////////////////////////////////////////////////////// day 5 /////////////////////////////////////////////////////////////

# print(0.1+0.2==0.3) (output)---false

# n= int (input("enter how many natural number you want:"))
# i=1
# while (i<=n):
#     print(i)
#     i=i+1
#     print(i)

# i=1
#     while (i<=n):
#     if i<(n-1):
#         print(i,end='-')
#     else:
#         print(i)
#         i=i+1

# 1*2*3*4*5
# n=5
# (n-4)(n-3)(n-2)(n-1)

# import random

# def generate_otp(length=4):
#     if length <= 0:
#         raise ValueError("OTP lenght must be positive.")
#     otp =''.joint([str(random.randint(0,9))for_in range(lenght)])
#     return otp

# otp= generate_otp()
# print("your OTP is:",otp)

# /////////////////////////////////////////////////////////// day 6 //////////////////////////////////////////////////////////////////////////

# n=int(input("enter how many rows you want"))
# i=1
# while i<=n:
#     print(n-1)
#     i=i+1

# n=5
# i=1
# while i<=n:
#     print('*'*i+''*(n-i))
#     i=i+1

# n=5
# i=1
# while i<=n:
#     print('*'*n)
#     i=i+1

# s='*'
# print(s*5)
# i=+1

# ////////////////////////////////////////////////////////////////// day 7 ///////////////////////////////////////////////////////////////

# n=5
# i=0
# while i<n:
#     print('*'*(n-i)+''*i)
#     i=i+1

# n=7
# i=0
# while i<n:
#     print(''*i+'*'*(n-i))
#     i=i+1

# n=2
# i=1
# while i<=n:
#     print('*'*i+''*(n-i))
#     i=i +1
#     print(i)
#     i=i-2
#     while i>=1:
#         i=i-1

# n=5
# i=0
# while i<n:
#     print(''*i+'*'*(n-i))
# i=i+1
# i=i-2
# while i>=0:
#     print(''*i+'*'*(n-i))
#     i=i-1

# n=int(input("enter any number:"))
# n=1
# tg=6
# while n>0:
#     tg=tg+1
#     n=n//10
#     print(tg,n)
# /////////////////////////////////////////////////number traingle////////////////////////////////////////////////////////////

# i=1
# num=1
# while i<=5:
#     j=1
#     while j <=i:
#         print(num,end=" ")
#         num+=1
#         j+=1
#         print()
#         i+=1
# ///////////////////////////////////////odd number pattern/////////////////////////////////////////////////////////////////
# i=1
# while i<=5:
#     j=1
#     num=1
#     while j <=i:
#         print(num,end=" ")
#         num+=2
#         j+=1
#         print()
# #         i+=1
# //////////////////////////////////////////////////// day 10 ////////////////////////////////////////////////////////////

# d=input("enter any dict")
# for i in d:
#     print(i)
#     print("thanks..")

# n=5
# i=1
# while i<=n:
#     print('+'+i)
#     i=i+1
# ////////////////////////////////////////////////// day 11 //////////////////////////////////////////////////////////////////

# n=10
# i=1
# while i<=n:
#     print(i)
#     i=i+1
#     if i==5:
#         continue
#     else:
#         print(i)
#         i=i+1

# n=5
# i=1
# while i<=n:
#     if i==5:
#         break
#     else:
#         print(i)
#         i=i+1
#         print("Hello")

# def fun_name(*args):
#     print(args)
#     print(type(args))
# fun_name()
# fun_name(10,20,30,40,50,60)

# def fun_name(x=0,y=0,z=0):
#     (f'{x,y,z,}')
# fun_name()
# fun_name(10)
# fun_name(20,10)
# fun_name(10,20,30)
# /////////////////////////////////default argument//////////////////////////////////////////////////

# def add_all(*n):
#     sum=0
#     for i in n:
#         sum=sum+i
#     print(f'sum is {sum}')
# add_all(10,20,30,40,50)

# def add_all(*n):
#     sum=0
#     for i in n:
#        print(i)
#        for j in i:
#          sum=sum+j
#          print(f'sum is {sum}')
# var=eval(input("enter any collection:"))
# add_all(var)

# def fun_name(x,y,z):
#     print(f'{x,y,z}')
# fun_name(y=10,x=5,z=3)

# def fun_name(x=0,y=0,z=0):
#     print(f'{x,y,z}')
# fun_name(x=10,y=20)
# fun_name()
# fun_name(10,20)
# fun_name(z=10,y=20,x=30)
# ///////////////////////////////////////variable scope////////////////////////////////////////////////////

# x,y=10,20
# def add():
#     print(x+y)
# add()

# x=10
# def show():
#     x=20
#     print(x)
# show()

# x,y=10,20
# def add():
#     x=20
#     print(x)
# add()
# print(x)

# def show():
#     global x
#     x=10
# show()
# print(x)

# x=10
# def add():
#     x=20
# print(globals('x'))
# add()

# def show_detail(name):
#     return name
# x=input("enter your name:")
# result=show_detail(x)
# print(result)

# l=[10,2,5,20,6,9,7]
# def max(x,y):
#     if x>y:
#         return x
#     else:
#         return y
# result=(max,l)
# print(result)

# ///////////////////////////////////////////////////////lambda/////////////////////////////////////////////////////
# l=[1,2,3,4,5]
# def squar (n):
#     return n*n
# result=list (map(squar,l))
# print(result)

# import functools
# l=[1,2,3,4,5]
# print(functools.reduce(lambda x,y: x+y,l))
# print(functools.reduce(lambda x,y : x if x>y else y,l))

# //////////////////////////////////////////////////decorator//////////////////////////////////////////////////////
# def decorator (x):
#     def inner (p,q,r):
#         p=p+1
#         q=q+2
#         r=r+3
#         z=x(p,q,r)
#         return z
#     return inner
# def add (a,b,c):
#     return a+b+c
# res=add(44,99,66)
# print(res)

# def decoorator (add):
#     def inner(x,y,z):
#      return inner
# @decorator
# def add(p,q,r):
#     print(p+q+r)
# add(10,20,30)

# /////////////////////////////////////////////////iterator///////////////////////////////////////////////////////////////
# def show():
#     for i in (1,1000):
#         yield i
# x=show()
# print(x)
# for i in x:
#     print(i)
#     print(next(x))

# l=[1,2,3,4,'python']
# l1=iter(l)
# print(l1)
# print(next(l1))
# print(next(l1))
# print(next(l1))
# print(next(l1))
    
