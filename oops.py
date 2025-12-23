# inbuilt function in polymorphism...............................................................................................................................
# x='python'
# # print(len(x))
# y=['python']
# print(len(y))

# # user define function in polymorphism............................................................................................................
# def add(x,y):
#     return (x+y)
# print(add(10,20))
# print(add('10','20'))

# inheritere and method............................................................................................................................
# class a:
#     def detail(self):
#         return None
# class b(a):
#     def detail(self):
#         return "from b class"
# class c(b):
#     def detail(self):
#         return "from c class"
# obj1=b()
# print(obj1.detail())
# obj2=c()
# print(obj2.detail())

# class student:
#     def detail(self):
#         print("i am student")
# class employe:
#     def detail(self):
#         print("i am employe")
# student().detail()
# employe().detail()

# class Animal:
#     def sound(self):         # Polymorphism
#         print("Animal sound")

# class Dog(Animal):            # Inheritance
#     def sound(self):
#         print("Dog barks")

# class Pet:
#     def _init_(self, name):    # Encapsulation + constructor
#         self.name = name

#     def show(self):
#         print(f"My pet name is {self.name}")

# d = Dog()
# d.sound()

# p = Pet("Tommy")
# p.show()

# Abstraction..................................................................................................................................
# class webpage(ABC):
#     def dashboard (self):
#         print("welcome to dashboard")
#     def userprofile(self):
#         print("welcome to profile page")
#     @abstractmethod
#     def login(self,user,passward):
#         pass
# class user(webpage):
#     def login(self,user,passward):
#         print("login sucsefully")
# obj=user()
# obj.userprofile()
# obj.dashboard()

# # encapsulation............................(public variable method)...........................................................
# class a:
#     x=10
#     def show(self):
#         print("hello")
# class b(a):
#     pass
# obj=b()
# print(obj.x)
# obj.show()
# print(a.x)

# ........................................protected variable method...........................................................
# class a:
#     _x=10
#     def show_(self):
#         print("hello")
# class b(a):
#     pass
# obj=b()
# print(obj._x)
# obj._show()
# print(a._x)

# ...................................................private variable method....................................
# class A:
#     __x=10
#     def __show(self):
#         print("hello")
# class B(A):
#     pass
# obj=B()
# print(obj.__x)
# obj.__show()
# print(a.__x)
# print(dir(A))
# print(A._A__x)

# def outer_fun(x):
#     def inner_fun(p,q):
#         res1=x(p,q)
#         return res1()
#     return inner_fun
# @outer_fun
# def add (s,t):
#     return s+t
# a=5
# b=10
# result=add(a,b)
# print(result)

# ......................................recarsion.............................................................................
# def natural_no (n):
#     if n==0:
#         return None
#     print(n)
#     natural_no(n-1)
# s=5
# natural_no(s)

# def natural_no (n):
#      if n==0:
#          return None
#      natural_no(n-1)
#      print(n)
# s=5
# natural_no(s)

# def natural_no (n):
#      if n==0:
#          return
#      natural_no(n-1)
#      print(2*n)
# s=5
# natural_no(s)

def natural_no (n):
     if n==0:
         return None
     natural_no(n-1)
     print(2*n/1)
s=5
natural_no(s)



