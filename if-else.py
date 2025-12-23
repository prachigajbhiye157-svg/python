# .......(1) wap to check given number is positive negative or zero.......................

# num=float(input("enter a number"))
# if num>0:
#     print("the number is positive..")
# elif num<0:
#     print("the number is negative..")
# else:
#     print("the number is zero..")

# .........(2) wap to check grater no amoungs these three numbers...........................

# x=int(input("enter first number.."))
# y=int(input("enter second number.."))
# z=int(input("enter third number.."))
# if x>y:
#     if x>z:
#         print("greater ni is (y):",x)
# else:
#     print("greater no is (z):",z)

# ..........(3) wap to check a person is eligible to vote or not.........................

# age=int(input("enter your age:"))
# if age >=22:
#     print("you are eligible to vote..")
# else:
#     print("you are not eligible to vote..")

# ............(4) wap to check given year is a leap year or not.........................

# year=int(input("enter a year:"))
# if (year %4==0 and year %100!=0) or (year %400==0):
#     print("it's a leap year..")
# else:
#     print("it's not a year..")

# .............(5) wap to check your gread based on your own score................................

# score=int(input("enter your score:"))
# if score>=90:
#     print("you got an A..")
# else:
#     if score>=80:
#         print("you got a B..")

# .............(6) wap to choose value within range of to 4.........................................

# print("please enter the value from 0 to 4")
# x=int(input("enter a number:"))
# if x==0:
#     print("you entered:",x)
# elif x==1:
#     print("you entered:",x)
# elif x==2:
#     print("you entered:",x)
# elif x==3:
#     print("you entered:",x)
# elif x==4:
#     print("you entered:",x)
# else:
#     print("beyond the range than specified")

# ..............(7) wap to calculate the square root of given number...................................

# num=float (input('enter a number:'))
# num_sqrt=num ** 0.5
# print('the square root of num:',num_sqrt)

# ..............(8) wap to find the area of triangle..............................................

# a= float(input('enter first side:'))
# b= float(input('enter second side:'))
# c= float(input('enter third side:'))
# s= (a+b+c)
# area=(s*(s-a)*(s-b)*(s-c))** 0.5
# print('the area of the triangle is:',area)

# ...............(9) python program to swap two variables.................................

# x=input('enter value of x:')
# y=input('enter value of y:')
# temp=x
# x=y
# y=temp
# print('the value of x after swapping:{}'.format(x))
# print('the value of y after swapping:{}'.format(y))
        
# by-using addition and subtraction...........................

# x=int(input('enter value of x:'))
# y=int(input('enter value of y:'))
# x=x+y
# y=x-y
# x=x-y
# print('the value of x after swapping:{}'.format(x))
# print('the value of y after swapping{}'.format(y))

# by-using multiplication and division..............................

# x=int(input('enter value of x:'))
# y=int(input('enter value of y:'))
# x=x*y
# y=x/y
# x=x/y
# print('the value of x after swapping:{}'.format(x))
# print('the value of y after swapping:{}'.format(y))

# .............(10) wap to check given no is prime or not......................................

# num=int(input('enter any number:'))
# factor=0
# if num==0 or num==1:
#     print(num,"is not a prime number")
# elif num>1:
#     for i in range(2,num):
#         if (num % i) ==0:
#             factor+=1
#             break
# if factor==0:
#     print(num,"is not a prime number")
# else:
#     print(num,"is a prime number")

# ...........(11) wap to take marks value user and show their total marks percentage and division.....................

# h=float (input("enter hindi marks:"))
# e=float (input("enter english marks:"))
# m=float (input("enter match marks:"))
# s=float (input("enter science marks:"))
# if h>=0 and h<=100 and e>=0 and e<=100 and m>=0 and m<=100 and s>=0 and s<=100:
#    total_marks=h+e+m+s
#    print("total marks =",total_marks)
# if h>34 and e>34 and m>34 and s>34:
#    percentage=(total_marks/400)*100
#    print("percentage=",percentage,'%')
# if percentage>=75:
#    print("first division with honours....!")
# elif percentage>=60 and percentage<75:
#    print("first division.....!")
# elif percentage>=45 and percentage<60:
#    print("second division.....!")
# elif percentage>=35 and parcentage<45:
#    print("third division....!")
# else:
#    print("fail.............")

# ...........(12) minimum balance penelty example..........................................

# balance=float(input("enter your account balance:"))
# if balance>=10000:
#     print("no penalty. you meet the minimum balance requirement..")
# elif balance>=5000:
#     print("warning maintain at least 10,000 to avoid penalties..")
# else:
#     print("200/-penalty imposed for low balance...")

# # .......(13) wap to take uase role provede role based dashbord..............................

# role=input("enter role(admin/customer/employe):").lower()
# if role=="admin":
#     print("redirecting to admin dashboard..")
# elif role== "customer":
#     print("redirecting to customer portal..")
# elif role== "employe":
#     print("redirection to employe panel..")
# else:
#     print("unknow role. acces denied..")

# ..........(14) wap to take loan_type from user and according to loan_type show their interest...................

# loan_type=input("enter loan type(home/car/personal):").upper()
# if loan_type=="HOME":
#     print("interest rate is 8.0%")
# elif loan_type=="PERSONAL":
#     print("interest rate is 13.5%")
# else:
#     print("interest loan type...")

# ............(15) wap to check bank account type..........................

# account_type=input("enter account type(saving/current/fixed):").lower()
# if account_type=="saving":
#     print("you selected a saving account.....")
# elif account_type=="current":
#     print("you selected a current account...")
# else:
#     print("invalid account type...")

# ...........(16) wap for ATM withdrawal system...............................

# balance=5000
# withdraw_amount=int(input("enter amount to withdraw:"))
# if withdraw_amount<=0:
#     print("invalid amount...")
# elif withdraw_amount>balance:
#     print("insufficient balance...")
# else:
#     balance -=withdraw_amount
#     print(f"withdraw successful... new balance :{balance}")

# ............(17) wap banking loan eligibility system...........................

# credit_score=int(input("enter your credit score:"))
# income=float(input("enter your monthly income:"))
# if credit_score>=750 and income>=30000:
#     print("eligible for permium loan...")
# elif credit_score>= 650 and income>=20000:
#     print("elgiible for standard loan....")
# elif credit_score>=550:
#     print("elingible f or basic loan with high interest....")

# .............(18) dynamic interest rate calculator.......................

# balance=float(input("enter your current balance:"))
# account_age=int(input("enter account age in years:"))
# if balance>=100000 and account_age>5:
#     interest_rate=7.0
# elif balance>=500000:
#     interest_rate=5.5
# elif balance>=100000:
#     interest_rate=4.0
# else:
#     interest_rate=2.5
# print(f"applicable interest rate:{interest_rate}%")

# ..........(19) wap to create multi-factor login system......................

# username=input("enter username:")
# password=input("enter password:")
# otp=input("enter OTP:")
# if username == "prachi123" and password == "pass123":
#     if otp =="4321":
#          print("login successful..")
#     else:
#          print("invalid OTP...")
# else:
#      print("invalid username or password...")

# ...........(20) wap to calculator tax bracket................................

# income=float(input("enter your annual income:"))
# if income<12000000:
#     tax_rate=0
# elif 15000000<income<=12000000:
#     tax_rate=30
# elif income>=15000000:
#     tax_rate=40
# else:
#     tax_rate=50
# print(f"your tax rate is {tax_rate}%")

# ...........(21) wap to calculate banking transaction fee based on account type...................

# transaction_type=input("enter transaction type(NEFT/IMPS/RIGS):").upper()
# amount=float(input("enter transaction amount:"))
# if transaction_type=="NEFT":
#     if amount<=10000:
#         fee=2.50
#     else:
#         5.00
# elif transaction_type=="IMPS":
#     if amount<200000:
#         fee=0
#     else:
#         25.00
# else:
#     print("invalid transaction type.....")