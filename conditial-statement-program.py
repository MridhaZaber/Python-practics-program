#1. Check Positive Number
'''num=int(input("Enter a number:"))
if num>0:
    print("Number is Positive")'''

#2. Check Negative Number

'''num=int(input("Enter a number:"))

if num<0:
    print("Number is negative")'''

#3. Check Zero

'''num=int(input("Enter a number:"))
if num==0:
    print("Number is Zero")'''

#4. Voting Eligibility
'''age=int(input("Enter a age"))
if age>=18:
    print("Eligibale to vote")
else:
    print("You are not eligiable for vote")'''
    
#5. Divisible by 5
'''num=int(input("Enter a number"))
if num%5==0:
    print("Divisible by 5")
else:
    print("Not devissible by 5")'''
    
#Divisible by 3

'''num=int(input("Enter a number"))
if num%3==0:
    print("divisible by 3")
else:
    print("Not disible by 3")'''
    
#7. Check Even Number

'''num=int(input("Enter a number"))
if num%2==0:
    print("Number is even")
else:
    print("Number is odd")'''
    
#8. Check Odd Number

'''num=int(input("Enter a number:"))
if num%2 != 0:
    print("Number is odd")'''
    
#9. Check Temperature


'''temperature=float(input("Enter the temperature:"))

if temperature>30:
    print("Temperature is hot!")'''
  
  #10. Check Password  
'''password=input("Enter password:")
if password == "python123":
    print("Login successfully!")'''

#Part 2: if-else Statement (11–20)
#11. Even or Odd

'''num=int(input("Enter a number:"))

if num%2==0:
    print("Even Number")
else:
    print("number is odd")'''
    #12. Positive, Negative or Zero
'''num=int(input("Enter a number:"))

if num>0:
    print("Positive number")
elif num<0:
    print("Negative Number")
else:
    print("Zero")'''

#13. Voting Eligibility

'''age=int(input("Enter yout age:"))

if age >=18:
    print("You can vote")
else:
    print("You are not eligiable for vote")'''
    
#14. Pass or Fail

'''marks=int(input("Enter a number:"))

if marks>=33:
    print("You are pass")
else:
    print("You are fail")'''
    
'''a=int(input("Enter first number"))
b=int(input("Enter second number"))

if a>b:
    print("Largest number:",a)
    
else:
    print("Largest number:",b)'''

#17. Leap Year

'''year=int(input("Enter a year:"))

if year%400==0 or (year%4 == 0 and year%100 != 0):
    print("Leap year")
else:
    print("Not leap year")'''
    


#18. Login System

'''username=input("Enter user name")
password=input("Enter Password")

if username == "admin123" and password == "123456789":
    print("Login Successfully")
else:
    print("Invalid cradential")'''
    
'''amount=float(input("Enter shopping amount:"))

if amount >= 5000:
    discount= amount * 0.10
    total=amount - discount
else:
    discount =0 
    total=amount
print("Discount:",discount)
print ("Final Amount:", total)'''    

#20. Check Adult or Minor

'''age=int(input("Enter your age:"))
if age>=18:
    print("Adult")
else:
    print("Not adult")'''
    

#PART 3: IF-ELIF-ELSE STATEMENT (21â€“30)
#--------------------------------------

#21. Grade Calculator

#marks=int(input("Enter your marks:"))

'''if marks >= 80 and marks <=100:
    print("Grade A+")
elif marks >=70:
    print("Grade A")
elif marks >=60:
    print("Grade A-")
elif marks >=50:
    print ("Grade B")
elif marks >=40:
    print("Grade C")
elif marks>=33:
    print ("Grade D")
elif marks>=0:
    print("Grade F")
    
else:
    print("Invalid number")'''
    

#22. Largest of Three 
# Numbers

'''a=int(input("Enter first number:"))
b=int(input("Enter Second number:"))
c=int(input("Enter third number:"))

if a>=b and a>=c:
    print("Largest number is a",a)
elif b>=a and b>=c:
    print("Largest number is b",b)
else:
    print("Largest number is c", c)'''
    
    
    
    
    
    #23. Day Calculator
#------------------
'''day=int(input("Enter day number(1-7):"))

if day==1:
    print("Satarday")
elif day==2:
    print("Sunday")
elif day==3:
    print("Monday")
elif day==4:
    print("Tuesday")
elif day==5:
    print("Wednesday")
elif day==6:
    print("Thrusday")
elif day==7:
    print("Friday")
else:
    print("Invalid day")'''
    
    #24. Month Calculator
    
'''month=int(input("Enter month number (1-12):"))

if month==1:
    print("January")
elif month==2:
    print("Februrary")
elif month==3:
    print("March")
elif month==4:
    print("April")
elif month==5:
    print("May")
elif month==6:
    print("June")
elif month==7:
    print("July")
elif month==8:
    print ("August")
elif month==9:
    print("Septembar")
elif month==10:
    print("October")
elif month==11:
    print("Novembar")
elif month==12:
    print("Decembar")
else:
    print("Invalid month") '''
    
#25. Electricity Bill Calculator
'''units= int(input("Enter electricity ubits:"))
if units<0:
    print("Invalid Units")
elif units <=100:
    bill =units*5
    print("Electricity Bill:" , bill,"TK")
elif units <=200:
    bill=units*7
    print("Electricity Bill:", bill, "TK")
    
else:
    bill=units*10
    print("Elctricity bill :", bill ,"TK")'''
    
           
    #26. Temperature Category
    
'''temperature=float (input("Enter temperature:"))
if temperature<10:
    print("Very Cold")
elif temperature<=20:
    print("Cold")
elif temperature <=30:
    print ("Normal")
else:
    print("Very Hot") '''
    
    
  #27. Simple Calculator
  
'''num1=float(input("Enter First Number:"))
num2=float(input("Enter Second Number:"))
operator=input("Enter operator(+,-,*,/):")

if operator == "+":
    print("Result:", num1+num2)
elif operator == "-":
    print ("Result:",num1-num2)
elif operator =="*":
    print("Result:",num1*num2)
elif operator=="/":
    print("Result:",num1/num2)
else:
    print("Invalid operator")  '''   
    
    #28. Age Category
    
'''age=int(input("Enter your age:"))
if age<0:
    print("Invalid age")
elif age<=12:
    print("Child")
elif age<=19:
    print("Teemager")
elif age<=59:
    print("Adult")
else:
    print("Senior Citizen")'''
    
    
#
#29. Traffic Signal
'''color=input("Enter traffic light color:").lower()
if color =="red":
    print("Stop")
elif color == "yellow":
    print("Wait")
elif color =="green":
    print("Go")
else:
    print("Invalid traffic signals")'''
    
#30. Number Range

'''num=int(input("Enter a number:"))
if num<0:
    print("Nagitive Number")
elif num<=10:
    print("Small Number")
elif num<=50:
    print("Medium number")
elif num <=100:
    print("Larger Number")
else:
    print("Very Large Number")  '''
    
#31. Login System

'''username=input("Enter username:")
if username == "admin":
    password= input("Enter password:")
    if password == "12345":
        print("Welcome Admin")
    else:print("Wrong Password")
    
else:
    print("Wrong username")'''
    
    #32. ATM Withdrawal
    
'''balance=float(input("Enter account balace:"))
amount=float(input("Enter withdrawal amount:"))
if amount >0:
    if amount <=balance:
        balance=balance-amount
        print("Withdrawal Successfully")
        print("Remaining Balance:", balance)
    else:
        print("Insufficient Balance")
else:
    print("Invalid Withdrawal Amount")'''
    
    #33. Admission Eligibility
'''ssc_result=input("Did you pass SSC? (yes/no)")
if ssc_result =="yes":
    gpa=float(input("Enter your GPA:"))
    if gpa >=4.00:
        print("Eligible for Admission")
    else:
        print("Gpa is too low")
else:print("Not Eligible for Admission")'''

#34. Driving License
'''age=int(input("Enter your age:"))
if age>=18:
    test=input("Did you pass driving test> (yes/no)").lower()
    if test =="yes":
        print("Eligiable for driving License")
    else:
        print("You must pass the driving test")
else:
    print("Age is not eligible")'''
    
    #35. Bank Loan
'''salary=float(input("Enter monthly salary:"))
if salary >=30000:
    age=int(input("Enter your age:"))
    if age >=21:
        print("Eligible for bank load")
    else:
        print("Age Requirment Not Met")
else:
    print("Salary Requirment Not Met")'''
    
#     36. Online Shopping
# -------------------

'''product_available=input("Is product available? (yes/no):").lower();
if product_available == "yes":
    balance=float(input("Enter your balance:"));
    price=float(input("Enter product price:"));
    if balance>=price:
        print("Purchase Successful");
        print("Remaining Balance:",balance-price);
    else:
        print("Insuficient Balance");
else:
    print("Product is out of stock")'''
    
#     37. Exam Result
# ---------------

'''marks=int(input("Enter your marks: "));
if marks >=33:
    if marks>=80:
        print("Excellent");
    else:
        print("Pass")
else:
    print("Fail")'''
    
    
# 38. Triangle Validation
# -----------------------

'''a=float(input("Enter first side:"))
b=float(input("Enter second side:"))
c=float(input("Enter third side:"))

if a>0 and b>0 and c>0:
    if a+b>c and a+c>b and b+c>a:
        if a==b and b==c:
            print("Equilateral Triangle")
        else:print("Valid Triangle")
    else:
        print("Invalid Triangle")
else:
    print("Sides mus be positive")'''
  
  
  
# 39. Username Validation
# -----------------------

'''username=input("Enter username:")

if username !='':
    if len (username) >=5:
        print("Valid Username")
    else:
        print("User name mus contain ar least 5 characters")
else:
    print("Username cannot be empty")'''
      

# 40. Discount System
# -------------------

'''amount = float(input("Enter shopping amount: "))
member = input("Are you a premium member? (yes/no): ").lower()
if member == "yes":
    discount = amount * 0.20
elif amount >= 5000:
    discount = amount * 0.10
else:
    discount = 0
total = amount - discount
print("Discount:", discount)
print("Final Amount:", total)'''

    
    
