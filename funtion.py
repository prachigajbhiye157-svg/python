# def display():
#     print("Hello")
# display()

# def display():
#     print("Hello")
#     x=display

# def display():
#     print("Hello")
# x=display()
# print(x)
# print(x)
# print(x)

# ///////////////////////////////////return keyworld////////////////////////////////////////////////
# def display():
#     return"Hello"
# print(display())

# def display():
#     return"Hello"
# print(display())

# def display():
#     return
# x=display()
# print(x)
# print(x)
# print(x)

# ////////////////////////////////////position argument//////////////////////////////////////////
# def fun_name (x,y,z):
#     print(f'{x,y,z}')

# p=int(input("Enter any value:"))
# q=input("Enter any value:")
# r=input("Enter any value:")
# fun_name(p,q,r,10)

# ////////////////////////////////////////default argument////////////////////////////////////////
# def fun_name(x=0,y=0,z=0):
#     print(f'{x,y,z}')
# fun_name()
# fun_name(10)
# fun_name(20,10)
# fun_name(10,20,30)

# //////////////////////////////////////////variable lenght//////////////////////////////////////
# def fun_name(*args):
#     print(args)
#     print(type(args))
# t=eval(input("Enter any tuple:"))
# fun_name(t)
# fun_name(10,20,30,40)

# def add_all(*n):
#     sum=0
#     for i in n:
#         sum=sum+i
#     print(f'sum is{sum}')
# add_all(10,20,30,40,50)

# def add_all(*n):
#     sum=0
#     for i in n:
#         print(i)
#         for j in i:
#             sum=sum+j
#     print(f'sum is {sum}')
# var=eval(input("Enter any collection:"))
# add_all(var)

# def add_all(*n):
#     print(n)
# var=eval(input("Enter any collection:"))
# add_all(*var)

# def display(x,y=0,*z):
#     print(f'{x,y,z}')
# display(10,20,30,40,50)

# ////////////////////////////keyword argument///////////////////////////////////////////////////
# def fun_name(x,y,z):
#     print(f'{x,y,z}')
# fun_name(y=10,x=5,z=3)

# ///////////////////////////default keyword argument///////////////////////////////////////
# def fun_name(x=0,y=0,z=0):
#     print(f'{x,y,z}')
# fun_name(x=10,y=20)
# fun_name()
# fun_name(z=10)

# /////////////////////////////////variable leghnt keyword argument//////////////////////////////
# def fun_name(**kwargs):
#     print(kwargs)
#     print(type(kwargs))
# var=eval(input("enter any dict:"))
# fun_name(**var)

# def fun_name(**n):
#     for k,v in n.items():
#         print(f'{k}={v}')
# var=eval(input("enter any dict:"))
# fun_name(**var)

# /////////////////////////////////////type of funtion//////////////////////////////////////////
# def show_detail(name):
#     return name
# x=input("enter your name:")
# result=show_detail(x)
# print(result)

# def show_detail(name):
#     print(name)
# x=input("enter your name:")
# show_detail(x)

# def show_detail():
#     x=input("enter any name:")
#     return x
# result=show_detail()
# print(result)

# //////////////////////////////////////////////////variable scope////////////////////////////////////////////
# x,y=10,20
# def add():
#     print(x+y)
# add()
# x=10
# def add():
#     x=20
#     print(x)
# add()

# x=10
# def add():
#     x=20
#     sum=globals()["x"]+x
#     print(sum )
#     add()

# x=10
# def show():
#     x=20
#     print(globals()['x'])
# show()

# ///////////////////////////////////////////////map()//////////////////////////////
# l=[1,2,3,4,5]
# def squar(n):
#     return n*n
# result=map(squar,l)
# print(result)
# print(list(result))

# map(fun_name,collection1,collention2,collection3)
# l1=[1,3,5,7]
# l2=[1,2,3]
# l3=[1,2,3,4,5,6,7]
# def add(x,y,z):
#     return x+y+z
# result=list(map(add,l1,l2,l3))
# print(result)

# ///////////////////////////////////////////////filter()///////////////////////////
# l=[1,2,3,4,5]
# def even(n):
#     if n%2==0:
#         return n
# result=filter(even,l)
# print(result)
# print(list(result))
    
# l=[1,2,3,4,5]
# def even(n):
#     if n%2==0:
#         return 'even'
#     else:
#         return 'odd'
# result=list(filter(evenodd,l))
# print(result)

# ///////////////////////////////////////////////reduce()/////////////////////////////////////////
# import functools
# l=[1,2,3,4,5,6]
# def add (x,y):
#     return x+y
# result= functools.reduce(add,l)
# print(result)

# from functools import reduce
# l=[10,2,5,20,6,9]
# def max(x,y):
#     if x>y:
#         return x
#     else:
#         return y
# reesult=reduce (max,l)
# print(result)

# # //////////////////////////////////////////////// lambda() /////////////////////////////////////////////
# p=lambda x,y:print(x+y) 
# # p(4,5)
# # print(p(3,4))
# z=p(4,5)
# print(z)
# print(z)
# print(z) 

# l=[1,2,3,4,5,6,7,8]
# print(list(filter(lambda n: n if n%2==0 else None,l)))

# import functools
# l=[1,2,3,4,5]
# print(functools.reduce(lambda x,y: x if x>y else y,l))
# print(functools.reduce(lambda x,y: x if x<y else y,l))

# /////////////////////////////////////////////////////////decorator///////////////////////////////////////////////////
# def outer(x):
#     def inner():
#         print("Welcome")
#         x()
#     return inner
# def display() :
#     print("Hello")
# res=outer(display)
# res()

# def outer(x):
#     def inner(p,q):
#         p= p+5
#         q= q+10
#         x(p,q)
#     return inner
# @outer
# def display(x,y):
#     print(x+y)
# display(10,20)

# def decorator (x):
#     def inner (p,q,r):
#         p=p-5
#         q=q-10
#         r=r-15
#         z=x(p,q,r)
#         return z
#     return inner
# @decorator
# def add (a,b,c):
#     return a-b-c
# res=add(2,4,6)
# print(10,20,30)

# def decorator(x):
#     def inner(p,q,r):
#         p=p+5
#         q=q+10
#         r=r+5
#         return p+q+r
#     return inner
# @decorator
# def add (a,b,c):
#     return a+b+c
# res=add(20,40,10)
# print(res)

# //////////////////////////////////////////////////////generator////////////////////////////////////////////////////////////
# def data():
#     for i in range(1,10):
#         yield i
# x=data()
# for i in x:
#     # print(i)
#     print(next(x))
#     print(next(x))
#     print("prachi")
#     print(next(x))
#     for i in x:
#         print(i)

# ///////////////////////////////////////////////////////iterator/////////////////////////////////////////////////////////////
# # l=[1,2,3,4,5,'python']
# l1=iter(l)
# print(l1)
# print(next(l1))
# print(next(l1)) 



        


    












    