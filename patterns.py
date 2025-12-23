# //////////////////////////////1////////////////////////////////
# n=int(input("enter how many rows you want"))
# for i in range(1,n+1):
#     j=1
#     for x in range(1,n+1):
#         print(j,end=" ")
# #         j=j+1
# #     print()

# ////////////////////////////2////////////////////////////////////
# n=int(input("enter how many rows you want"))
# for i in range(1,n+1):
#     j=1
#     for x in range(1,i+1):
#         print(j,end=" ")
#         j=j+1
#     print()

# /////////////////////3/////////////////////////////////////////////////////////
# n=int(input("enter how many rows you want"))
# for i in range(1,n+1):
#     j=1
#     for x in range(1,i+1):
#         print(2*j,end=" ")
#         j=j+1
#     print()

# ///////////////////////////4/////////////////////////////////////////////
# n=int(input("enter how many rows you want"))
# for i in range(1,n+1):
#     j=1
#     for x in range(1,i+1):
#         print(2*j-1,end=" ")
#         j=j+1
#     print()

# /////////////////////////5///////////////////////////////////////////
# n=int(input("enter how many rows you want"))
# for i in range(1,n+1):
#     j=1
#     for x in range(1,i+1):
#         print(2*j,end=" ")
#         j=j+1
#     print()

# /////////////////////6////////////////////////////////////////////////////////
# n=int(input("enter how many rows you want"))
# for i in range(1,n+1):
#     j=1
#     for x in range(1,i+1):
#         print(j,end=" ")
#         j=j+1
#     print()

# /////////////////////////////7//////////////////////////////////////////
# n=int(input("enter how many rows you want"))
# for i in range(1,n+1):
#     j=1
#     for x in range(1,i+1):
#         print(2*j-1,end=" ")
#         j=j+1
#     print()

# //////////////////////////////8/////////////////////////////////////////////
# n=int(input("enter how many rows you want"))
# for i in range(1,n+1):
#     j='A'
#     for x in range(1,n+1):
#         print(j,end=" ")
#         j=chr(ord(j)+1)
#     print()

# ////////////////////////////////////9/////////////////////////////////////
# n=int(input("enter how many rows you want"))
# for i in range(1,n+1):
#     j='A'
#     for x in range(1,i+1):
#         print(j,end=" ")
#         j=chr(ord(j)+1)
#     print()

# ////////////////////////// 10 /////////////////////////////////////////////

# n=int(input("enter how many rows you want"))
# j='A'
# for i in range(1,n+1):
#     for x in range(1,i+1):
#         print(j,end=" ")
#         j=chr(ord(j)+1)
#     print()


# ////////////////////////////// 11 ////////////////////////////////////////////
# n=int(input("enter how many rows you want"))
# j='A'
# for i in range(1,n+1):
#     print(' ' * (n-i), end='')
#     line=[]
#     for _ in range(i):
#         line.append(chr(ord(j)))
#         j=chr(ord(j)+1)
# print(' '.join(line))

# /////////////////////////////// 12 ////////////////////////////////////////////////
# n=int(input("enter how many rows you want"))
# for i in range(1, n + 1):
#     j='A' 
#     print(' '*(n-i),end='')
#     line=[]
#     for _ in range(i):
#         line.append(chr(ord)(j))
#         j=chr(ord(j)+1)
#     print(' '.join(line))

# ///////////////////////////////// 13 ///////////////////////////////////////////////////
# n=int(input("enter how many rows you want"))
# for i in range(1,n+1):
#     j=1
#     print(' '*(n-1),end='')
#     line=[]
#     for _ in range(i):
#         line.append(str(j))
#         j=j+1
#     print(' '.join(line))

# ////////////////////////////////// 14 //////////////////////////////////////////////////////////
# j=1
# n=int(input("enter how many rows you want"))
# for i in range(1,n+1):
#     print(' '*(n-1),end='')
#     line=[]
#     for _ in range(i):
#         line.append(str(j))
#         j=j+1
#     print(' '.join(line))

# /////////////////////////////////////// 15 //////////////////////////////////////////////////////////
# n=int(input("enter the number of rows:"))
# for i in range (1,n+1):
#     print("*"*i)

# ///////////////////////////////////////// 16 /////////////////////////////////////////////////////////
# n=int(input("enter the number of rows:"))
# for i in range (1,n+1):
#     print("* "*i)

# ////////////////////////////////////////// 17 //////////////////////////////////////////////////////////
# n=int(input("enter the number of rows:"))
# for i in range (1,n+1):
#     print(" "*(n-i),"*"*i)

# /////////////////////////////////////////// 18 //////////////////////////////////////////////////////////
# /n=int(input("enter the number of rows:"))
# for i in range (1,n+1):
#     print(" "*(n-i),"*"*i)

# ///////////////////////////////////////////// 19 ///////////////////////////////////////////////////////
# n=int(input("enter the number of rows:"))
# for i in range (1,n+1):
#     print(" "*(n-i),"*"*(2*i-1))

# # //////////////////////////////////////////////// 20 ///////////////////////////////////////////////////////
# n=int(input("enter the number of rows:"))
# for i in range (1,n+1):
#     print(" "*(n-i)," *"*i)

# ////////////////////////////////////////////////// 21 ///////////////////////////////////////////////////////
# n=int(input("enter the number of rows:"))
# for i in range (n,0,-1):
#     print("*"*i)

# # ////////////////////////////////////////////////// 22 ////////////////////////////////////////////////////////
# n=int(input("enter the number of rows:"))
# for i in range (n,0,-1):
#     print(" "*(n-i)," *"*i)

# /////////////////////////////////////////////////// 23 //////////////////////////////////////////////////////////
# n=int(input("enter the number of rows:"))
# for i in range (1,n+1):
#     print(" "*(n-i),"* "*i)
#     m=n-1
#     for i in range(m,0-1):
#         print(" "*(m-i)," *"*i)

# /////////////////////////////////////////////////// 25 //////////////////////////////////////////////////////////////
# n=int(input("enter the number of rows:"))
# for i in range (0,n+1):
#     print("* "*i)
# m=n-1
# for i in range(m,0,-1):
#     print("* "*i)

# /////////////////////////////////////////////////// 26 //////////////////////////////////////////////////////////////
# n=int(input("enter the number of rows:"))
# for i in range (0,n+1):
#     print(" "*(n-i),"*"*i)
# for i in range(n,0,-1):
#     print(" "*(n-i),"*"*i)