# def val():
#     word = "learning"
#     with open("practice.txt", "r") as f:
#         data = f.read()
#         if(data.find(word) != -1):
#             print("found")
#         else:
#             print("not found")
# val()

# def linecheck():
#     word = "programming"
#     data = True
#     line_no = 1
#     with open("practice.txt", "r") as f:
#         while data:
#             data = f.readline()
#             if(word in data):
#                 print(line_no)
#                 return
#             line_no += 1
#     return -1
# linecheck()

# i = 0
# with open("practice.txt", "r") as f:
#     data = f.read()
#     num = data.split(",")
#     for val in num:
#         if(int(val) % 2 == 0):
#              i += 1
# print(i)

# def changename():
#     with open("practice.txt", "r") as f:
#         data = f.read()

#     new_data = data.replace("java", "python")
#     print(new_data)

#     with open("practice.txt", "w") as f:
#         f.write(new_data)
# changename()
# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def avg(self):
#         sum = 0
#         for val in self.marks:
#             sum += val
#         print("hi", self.name, "ur avg is:", sum/3)


# s1 = Student("karan",[78,78,90])
# s1.avg()

# class Account:
#     def __init__(self, balance, account_no):
#         self.balance = balance
#         self.account_no = account_no

#     def debit(self, amount):
#         self.balance -= amount
#         print("rs.", amount, "was debited")
#         print("total balance=", self.rem_bal())

#     def credit(self, amount):
#         self.balance += amount
#         print("rs.", amount, "was credited")
#         print("total balance=", self.rem_bal())

#     def rem_bal(self):
#         return self.balance

# acc1 = Account(10000, 12345)
# acc1.credit(105000)
# acc1.debit(88000)

# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math

    # @property
#     def percentage(self):
#         return str((self.phy + self.chem + self.math) / 3) + "%"
    
# stu1 = Student(98, 97, 90)
# print(stu1.percentage)

# stu1.phy = 86
# print(stu1.percentage)

# class Complex:
#     def __init__(self, real, img):
#         self.real = real
#         self.img = img
    
#     def shw_num(self):
#         print(self.real,"i +",self.img,"j")

# num1 = Complex(1,3)
# num1.shw_num()

# class Circle:
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return (22/7) * self.radius ** 2

#     def perimetre(self):
#         return 2 * (22/7) * self.radius
# cir1 = Circle(21)
# print(cir1.area())
# print(cir1.perimetre())

# class Employee:
#     def __init__(self, role, department, salary):
#         self.role = role
#         self.department = department
#         self.salary = salary

#     def shw_dtl(self):
#         print("role =", self.role)
#         print("department =", self.department)
#         print("salary =", self.salary)

# class Engineer(Employee):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         super().__init__("engineer", "it", 70000)

# eng1 = Engineer("modi", 70)
# eng1.shw_dtl()

# class Order:
#     def __init__(self, item, price):
#         self.item = item
#         self.price = price

#     def __gt__(self, odr2):
#         return self.price > odr2.price
    
# odr1 = Order("apple", 100)
# odr2 = Order("banana", 50)

# print(odr1 > odr2)

# a = int(input("A : "))
# g = input("M/F : ")
# if((a == 1 or a == 2) and g == "M"):
#     print("fee is 100")
# elif(a == 3 or a == 4 or g == "F"):
#     print("fee is 200")
# elif(a == 5 and g == "M"):
#     print("fee id 300")
# else:
#     print("no fee")

# age = int(input("num :"))
# vote = ("yes", "no") [age < 18]
# print(vote)

# sly = float(input("enter sly :"))
# tax = sly*(0.1, 0.2) [sly > 50000]
# print(tax)

# superhero_name = (input("enter the superhero name :"))
# starts_with_s = superhero_name.lower().startswith("s")

# print("does the name start with s or S", starts_with_s)


# a = float(input("enter first number :"))
# b = float(input("enter second number :"))
# op = input("enter the operator(+,-,*,/,%,**) :")

# if op == '+':
#     print(a+b)
# elif op == '-':
#     print(a-b)
# elif op == '*':
#     print(a*b)
# elif  op == '/':
#     print(a/b)
# elif op == '**':
#     print(a**b)
# else:
#     print("not found")

# a = int(input("enter first num :"))
# b = int(input("enter second num :"))

# for i in range(1, 1001):
#     if i % a == 0 and i % b == 0:
#         print(i, "is divisible by both input ")
#         break

# records = [(101,"alice",50000),
#         (102,"bob",65000),
#         (103,"charlie",45000)
#         ]
# info = int(input("enter the employee's ID:" ))

# for employee in records:
#     employee_id = employee[0]

#     if employee_id == info:
#         print("employee found !")
#         print("employee ID:",employee[0])
#         print("employee name :",employee[1])
#         print("employee salary :", employee[2])
#         found = True
#         break
# if found == False:
#         print("employee not found")

# def cal_gst(price):
#     new_price = price + price * 0.18
#     print(new_price)

# cal_gst(100)
# cal_gst(1000)

# def check_num (num):
#     if num % 2 == 0:
#         print(num, " is even num.")
#     else:
#         print(num, " is odd num.")
# check_num(6)
# check_num(7)

# def count_vowels(text):
#     count = 0
#     for character in text.lower():
#         if character in "aeiou":
#             count += 1
#     return count
# result = count_vowels("tony stark nomaan")
# print("number of vowels :", result)
        
# def check_prime(num):
#     if num <= 1:
#         print(num, "is not prime")
#         return
#     for i in range(2, num):
#         if num % i == 0:
#             print(num,  "is not prime")
#             return
#     print(num,"is prime")
# check_prime(7)
# check_prime(10)

# def cal_avg(marks):
#     if len(marks) == 0:
#         return 0
#     average = sum(marks)/len(marks)
#     return average
# student_marks = [80,90,78,45,67]
# result = cal_avg(student_marks)
# print("avrage marks is :", result)
        
# import random

# def play_game():
#     lucky_num = random.randint(1, 50)

#     while True:
#         user_num = int(input("guess the lucky num :"))

#         if user_num == lucky_num:
#             print("you won the game. GAME OVER !!!")
#             break
#         elif user_num < lucky_num:
#             print("too loww")
#         else :
#             print("too high")

#     print("thankyou for playing .")

# play_game()
# def fact(n):
#     if(n == 1 or n == 0):
#         return 1
#     return fact(n-1)*n
# print(fact(5))
# with open("practice.txt","r") as f:
#     data = f.read()

# new_data = data.replace("java","python")
# print(new_data)

# with open("practice.txt","w") as f:
#     f.write(new_data)

# def find():
#     word = "learning"
#     with open("practice.txt","r") as f:
#         data = f.read()
#         if (data.find(word) != -1):
#             print("found")
#         else:
#             ('not found')
# find()

# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
#     def avg(self):
#         sum = 0
#         for val in self.marks:
#             sum += val
#         print("hi",self.name,"ur avg score is:",sum/3)

        
# s1 = Student("nomaan",[89,90,99])
# s1.avg()
    
# class Account:
#     def __init__(self, balance, acc_no):
#         self.balance = balance
#         self.acc_no = acc_no
        
#     def debit(self, amount):
#         self.balance -= amount
#         print("rs",amount,"is debited")
#         print("total balanace remaning:",self.rem_balance())

#     def credit(self, amount):
#         self.balance += amount
#         print("rs",amount,"is credited")
#         print("total balanace remaning:",self.rem_balance())
        
#     def rem_balance(self):
#          return self.balance
    
# acc1 = Account(10000,123)
# acc1.debit(1000)
# acc1.credit(2000)
    
# class Car:
#     def __init__(self, type):
#         self.type = type

#     @staticmethod
#     def start():
#         print("car started...")

#     @staticmethod
#     def stop():
#         print("car stop...")

# class ToyotaCar(Car):
#     def __init__(self, name, type):
#         self.name = name
#         super().__init__(type)

# car1 = ToyotaCar("innova", "disel")
# print(car1.name)
# print(car1.type)
# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math

#     @property
#     def percentage(self):
#         return str((self.phy + self.chem + self.math)/3) + '%'

# stu1 = Student(56,78,90)
# print(stu1.percentage)

# stu1.phy = 90
# print(stu1.percentage)

# class Circle:
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return (22/7) * self.radius ** 2

#     def perimeter(self):
#         return 2 * (22/7) * self.radius

# c1 = Circle(21)
# print(c1.area())
# print(c1.perimeter())

# class Employee:
#     def __init__(self, role, department, salary):
#         self.role = role
#         self.department = department
#         self.salary = salary

#     def showdetails(self):
#         print("role =", self.role)
#         print("department =", self.department)
#         print("salary =", self.salary)

# class Engineer(Employee):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         super().__init__("manager","IT",50000,)

# engg = Engineer("nomaan", 30)
# engg.showdetails()

# def cal_avg(marks):
#     total = sum(marks.values())
#     average = total/len(marks)
#     return total, average
# student = {"name": "rahul", "marks":{"math": 80, "phy": 89, "chem": 98}}

# print("student:", student["name"])

# for subject,mark in student["marks"].items():
#     print(subject, ":", mark)

# total,avgerage = cal_avg(student["marks"])
# print("total:", total)
# print("average marks:", avgerage)

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def detail(self):
#         print("name:" , self.name)
#         print("salary:", self.salary)

# employees = [Employee("anuj", 40000),
#              Employee("rahul", 50000),
#              Employee("sneha", 60000)]

# for emp in employees:
#     emp.detail()
#     print()

numbers = [1,20,30,35,36,47,90]
def sep_num(numbers):
    even = []
    odd = []
    for val in numbers:
        if val % 2 == 0:
            even.append(val)
        else:
            odd.append(val)

    return even, odd
even, odd = sep_num(numbers)
print("even num :", even)
print("odd num :", odd)
