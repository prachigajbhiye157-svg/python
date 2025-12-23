# d={'x':10,'y':20,'z':30}
# print(d.get('x'))
# print(d.get('xyz','guest'))

# print(d.keys())
# print(d.values())
# print(d.items())

# d1=d.copy()
# print(d1,d)
# print(id(d1),id(d))

# d.clear()
# print(d)
# print(id(d))

# print(dir(dict))
# print(dir(list))
# print(dir(tuple))
# print(dir(set))

# my_set ={'x','4','z',10,20,'p',30}
# print(my_set)
# print(len(my_set))
# print(type(my_set))
# print(id(my_set))

# s1 ={1,2,3,4,5}
# s2 ={4,5,6,7,8}
# print(s1.union(s2))
# print(s1.intersection(s2))
# print(s1.difference(s2))
# print(s2.symmetric_difference(s1)) 

# s1,s2={1,2,3,4,5},{4,5,6,7,8}
# s2. intersection_update (s1)
# print(s2)

# s1={1,2,3,4,5.6,7,8,}
# s2={4,5,6,7,8}
# print(s1.issuperset(s2))
# print(s1.issubset(s2))

# l=[1,2,'python','java']
# fs= frozenset(l)
# print(fs,type(fs))
# print(min(fs))
# print(max(fs))
# print(len(fs))
# print(id(fs))

# fs1=frozenset({10,20,30,'python'})
# fs2=frozenset({2,4,6,8,'java','python'})
# print(fs1.isdisjoint(fs2))
# print(fs1.issubset(fs2))
# print(fs1.issuperset(fs2))

# x=True
# print(x)
# print(type(x))

# x=None
# print(x)
# print(type(x))

# x=range(10)
# print(x)
# print(type(x))

# ////////////////////////////////////////////empty data-types///////////////////////////////////////////////////////////////

# import sys
# x=set()
# x=list()
# x=dict()
# x=tuple()
# x=frozenset()
# x=int()
# y=sys.getsizeof(x)
# print(y)

# import sys
# x=complex()
# y=sys.getsizeof(x)
# print(y)

# /////////////////////////////////////////////////// conditional statement ////////////////////////////////////////////////////

# x= eval (input("enter any value"))
# if isinstance (x,object):
#     print ('user gives python objects')

# x= int (input ("enter any number:"))
# if (x%2==0):
#     print("give vale is evel")
#     print("Thanks for visit")

# x=int(input("enter any value"))
# if x%2==0:
#     print("given value is positive")
#     print("not a even negative")
#     print("thank for checking") 

# x=int(input("enter any value"))
# if x%5==0:
#     print("given value is positive")
#     print("not a even negative or positive")
#     print("thaks for visit")

# ////////////////////////////////////////////////////// if elif statement /////////////////////////////////////////////////

# n= int(input("enter any value"))
# if n>0:
#     print(f'given value {n}is positive')
# elif n==0:
#     print(f'given value {n}is zero')
# elif n<0:
#     print(f'given value {n}is negative')

# n= int(input("enter any value"))
# if n>0 and n<=10:
#     print(f'given value {n}lies in b/w 0-10')
# elif n>10 and n<=20:
#     print(f'given value{n}lies in b/w 11-20')
# elif n>20 and n<=30:
#     print(f'given value {n}lies in b/w 21-30')
#     eles:
#     print(f'given value {n} valid for check condition')

# //////////////////////////////////////////////////////Iterative statement//////////////////////////////////////////////////////////////////////////
# print(0.1+0.2==0.3)


# n= int (input("enter how many nature number you want:"))
# i=1
# while (i<=n):
#  print(i)
#  i=i+1

# i,sum=1,0
# while(i<=n):
#     sum=sum+i
#     if i<=(n-1):
#         print(i,end='+')
#     else:
#         print(i,end='=')
#         i=i+1
#         print(sum)

# //////////////////////////////////////////////////////// while loop///////////////////////////////////////////////////////////

# n=5
# i=1
# while i<=n:
#     print('*'*n)
#     i=i+1

# n=1
# i=1
# while i<=n:
#     print(' '*(n-i)+'*'*i)
#     i=i+1

# n=int(input("enter how many rows you want"))
# i=5
# while i<=n:
#     print(' '*(n-i)+'*'*i)
#     i-0

# n=5
# i=0
# while i<n:
#     print('*'*(n-i)+''*i)
#     i=i+1

# n=5
# i=0
# print(' '*i+'*'*(n-i+1))
# i=i+1

# n=5
# i=1
# while i<=n:
#     print('*'*i+''*(n-i))
#     i=i+1
#     print(i)

#     i=i-2
#     while i>=1:
#         print('*'*i+''*(n-i))
#         i=i-1

# n=5
# i=1
# while i<=n:
#     print('* '*i+' '*(n-i))
#     i=i+1
#     print(i)

# n=5
# i=0
# while i< n:
#     print(''*i+'*'*(n-i))
#     i=i+1
#     i=i-2
# while i>=0:
#         print(''*i+'*'*(n-i))
#         i=i-1

# ///////////////////////////////////////////////// Armstrong ////////////////////////////////////////////////////////////////////

# n=int(input("enter any number:"))
# q=p=n
# sum=0
# tg=0
# while n>0:
#     tg=tg+1
#     n=n //10
#     print(f'total digit of is {tg}') 
# while p>0:
#     last_digit=x% 10
#     sum=sum+ last_digit ** tg
#     p=p//10
#     if q==sum:
#         print("Aemstrong")
#     else:
#         print("Armstrong")

# x=y=0
# print(x,y)
# x=10
# print(x)
# print(y)

# ////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# ch="A"
# n=5
# i=1
# while i<=5:
#     print(ch,end='')
#     ch=chr(ord(ch)+1)
#     chr(65+1)
#     i=i+1

# n=5
# ch='A'
# i=1
# while i<=n:
#     J=1
#     while J<=i:
#         print(ch,end='')
#         ch=chr(ord(ch)+2)
#         J=J+1
#         print()
#         i=i+1

#         n=5
#         j='A'
#         i=1
#         while i<=n:
#             j=1
#             print(j,end='')
#             j=chr(ord(j)+1)
#             j=j+1
#             print()
#            i=i+1
# # //////////////////////////////////////////////////for loop /////////////////////////////////////////////////////////////////
# d=eval(input("enter any list:"))
# for i  in d.values():
#  print(i)
# print("Thanks...")

# for i in range(10):
#     print(i)

# n=5
# for i in range(1,n+1):
#     print('*'*i)

# n=5
# i=1
# while i<=n:
#      print('*'*i)
#      i=i+1
# n=5
# for i in range(1,n+1):
#           print('*'*i)

# n=5
# for i in range(0,n):
#         print('*'*(n-i)+' '*i)
# for i in range(2,n+1):
#                 print('*'*i)

# ////////////////////////////////////////////////Transfer statment/////////////////////////////////////////////////////////////
# n=10
# i=1
# while i<=n:
#     if i%2!=0:
#         i=i+1
#         continue
#     else:
#         print(i)
#         i=i+1

# n=10
# i=1
# while i<=n:
#     if i==5 or i==6 or i==7:
#      pass

#     else:
#         print(i)
#     i=i+1
# /////////////////////////////////////break loop////////////////////////////
# n=5
# i=1
# while i<n:
#     if i==5:
#         break
#     else:
#         print(i)
#         i=i+1
#         print("Hello..")

# ///////////////////////////////////////////////calculatar //////////////////////////////////////////////////////////////////////////
# while(True):
#      print("1.Addition\n2.Substration\3.multi\n4.Division\n5.Exit")
# n= int(input("please select any of one option:"))
# if n in (1,2,3,4,5):
#      if n in (1,2,3,4):
#          pass
#      else:
#          break
# else:
#     print("please select valid option")
# /////////////////////////////////////////////////////division///////////////////////////////////////////////////////////////////

    
        





 