# ..........(1) wap to give list of all factors for any number.........................

# n=int(input("enter any no:"))
# factors=[]
# for i in range(1,n+1):
#     if n%i==0:
#         factors.append(i)
# print("factors are :",factors)

# ...........(2) wap to arrenge all items from list in assending order......................

# l=[64, 34, 25, 12, 22, 11, 90, 5]
# n=len[l]
# for i in range(n-1):
#     for j in range(n-i-1):
#         if l [j] > l[j+1]:
#             l [j], l[j+1]=l[j+1], l[j]
# print(l)

# ............(3) wap to arrenge all items from list in desending order......................

# l=[64, 34, 25, 12, 22, 11, 90, 5]
# n=len[l]
# for i in range(n-1):
#     for j in range(n-i-1):
#         if l[j] < [j+1]:
#             l[j], l[j+1]=l[j+1], l[j]
# print(l)

# ............(4) wap to find maximum digit in given list......................................

# l=[2,4,9,3,5]
# max=l[0]
# for i in range(len(l)-1):
#     if l[i]>l[i+1]:
#         max=l[i]
#         l[i], l[i+1]=l[i+1],l[i]
#     else:
#         max=l[i+1]
# print(max)

# .............(5) wap to find minimum digit in given list..............................

# l=[2,4,9,3,5]
# min=l[0]
# for i in range(len(l)-1):
#     if l[i]<l[i+l]:
#         min=l[i]
#         l[i],l[i+1]=l[i+1],l[i]
#     else:
#         min=l[i+1]
# print(min)

# ...........(6) wap to check given number is either perfact number or not..............................

# n=int(input("enter any no:"))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sun=sun+i
# if n==sum:
#     print(f'given number{n}is perfect number')
# else:
#     print(f'given number{n}is not perfect number')

# ..............(7) wap to arrenge all even and odd not at a place..............................

# l=[10,20,30,40]
# l1=[]
# for i in l:
#     if i %2==0:
#         l1.append(i)
# for i in l:
#     if i%2 !=0:
#         l1.append(i) 
# print(l1)  

# ................(8) wap to arrenge all zeroes at the end.............................

# l=[2,0,3,0,1,0,5]
# l1=[]
# for i in l:
#     if i !=0:
#         l1.append(i)
#         n=len(l)-len(l1)
# for i in range(n):
#     l1.append(0)
# print(l1)

# ..............(9) wap to arrenge below menrtion format............................

# l=[1,1,1,2,3,4,3,4,2,5,6,5,7]
# output_dict={}
# for item in l:
#     if item in output_dict:
#         output_dict[item] +=1
#     else:
#         output_dict[item] =1
# print(output_dict)

# .............(10) wap to finout LCM amoung two values...........................

# x=int(input("enter any number:"))
# y=int(input("enter any number"))
# if x > y :
#     greater=x
# else:
#     greater=y
# while(True):
#     if ((greater % x==0) and (greater % y==0)):
#         lcm=greater
#         break
#     greater +=1
# print("LCM of {} and {} is {}".format(x,y,lcm))

# ................(11) wap to findout HCF amoung given two values..........................

# x=int(input("enter any no:"))
# y=int(input("enter any no:"))
# if x>y:
#     smaller=y
# else:
#     smaller=x
# for i in range(1,smaller+1):
#     if (x%i==0 and y%i==0):
#         hcf=i
# print("HCF of {} and {} is {}".format(x,y,hcf))