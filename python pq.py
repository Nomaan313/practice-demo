# light = "yellow" 

# if(light == "red"):
#     print("stop")
# elif(light == "green"):
#     print("gooo")
# elif(light == "yellow"):
#     print("ready") 
# else:
#     print("jadoo")   

# age = 12

# if(age >= 18):
#     print("vote kar sakta hai")
# else:
#     print("nikal ja yaha se")
# marks = int(input("enter the marks :"))

# if(marks >= 90):
#     grade = "A"
# elif(marks >= 80 and marks < 90):
#     grade = "B"
# elif(marks >= 70 and marks < 80):
#     grade = "C"
# else:
#     grade = "D"

# print("the result is :", grade)
# age = 97

# if(age >= 18):
#     if(age >= 80):
#         print("mar jayega bude")
#     else:
#         print("chala sakta hai")
# else:
#     print("chal bhag")

# num = int(input("enter the number :"))


# if(num % 2 == 0):
#     print("even")
# else:
#     print("odd")
# a = int(input("enter first number :"))
# b = int(input("enter second number :"))
# c = int(input("enter third number :"))

# if(a >= b and a >= c):
#     print("frist number is greater", a)
# elif(b >= a and b >= c):
#     print("second numner is greater", b)
# else:
#     print("third is greater", c)
# a = int(input("enter the number :"))

# if(a % 7 == 0):
#     print("this is mutiple of 7")
# else:
#     print("this is not
# str = ["shaikh", "nomaan", 89, 89.7, 1, 2]
# print(str[:-1])

# list = [1,3,4,5]
# list.pop(1)
# print(list)
# tup = (1, 3 , 4, 2, 2)
# print(tup.index(4))


# first = (input("enter first movie name :"))
# second = (input("enter second movie name :"))
# third = (input("enter third movie name :"))

# movies = [first, second, third]
# print(movies)

# movies = []
# movies.append(input("enter 1 mov :"))
# movies.append(input("enter 2 mov :"))
# movies.append(input("enter 3 mov :"))

# print(movies)

# list = [1, "abc", "abr", 1]
# cpylist = list.copy()
# cpylist.reverse()

# if(cpylist == list):
#     print("palindrome")
# else:
#     print("not palindrome")

# tup = ("c", "d", "a", "a", "b", "b", "a")
# print("no of student gets A :",tup.count("a"))

# list = ["c", "d", "a", "a", "b", "b", "a"]
# print(prin[1])list.sort()
# print(list)

# a = int(input("enter 1st num :"))
# b = int(input("enter 2nd num :"))

# print(a >= b)
# a = float(input("enter first num :"))
# b = float(input("enter second num :"))

# print("the avg is :", (a+b)/2)
# dict = {
#     "cat" : "a small animal",
#     "table" : ["a piece of furniture", "list of facts and figures"]
# }
# print(dict)
# sub = {"python", "java", "c++", "python", "javascripy", "java", "python", "java", "c++", "c"
# }
# print(len(sub))


# marks = {}

# a = int(input("enter the phys marks :"))
# marks.update({"phys" : a})

# b = int(input("enter the chem marks :"))
# marks.update({"chem" : b})

# c = int(input("enter the math marks :"))
# marks.update({"math" : c})

# print(marks)
# values = {
#     ("float", 9.0),
#     ("int", 9)
# }
# print(values)

# num = 1
# while num <= 20 :
#     print("hello", num)
#     num += 1
   

# x = 10
# while x >= 1 :
#     print(x)
#     x -= 1

# n = int(input("enter value : "))
# i = 1
# while i <= 10 :
#     print(n*i)
#     i += 1

# num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# idx = 0
# while idx < len(num):
#     print(num[idx])
#     idx += 1

# num = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# x = 36 
# i = 0
# while i < len(num):
#     if(num[i] == x):
#         print("found at index", i)
#     i += 1
# a = 1
# while a <= 5:
#     print(a)
#     if(a == 4):
#         break
#     a += 1

# a = 1
# while a <= 5:
#     if(a == 4):
#         a += 1
#         continue
#     print(a)
#     a += 1
  
# num = "nomaan"
# for ele in num:
#     print(ele)
# else:
#     print("the end")

# num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# for ele in num:
#     print(ele)

# num = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 36 )
# x = 36
# i = 0
# for ele in num:
#     if(ele == x):
#         print("found", i)
#         break
#     i += 1

# for ele in range(5):
#     print(ele)

# num = range(5)
# for ele in num :
#     print(ele)

# num = range(2, 10)
# for i in num:
#     print(i)

# for i in range(2, 5):
#     print(i)

# for i in range(1, 100, 2):
#      print(i)

# num = range(100, 0, -1)
# for i in num:
#     print(i)

# n = int(input("enter the num :"))
# for i in range(1, 11):
#     print(n*i)

# for i in range(5):
#     pass
# print("nomaan")

# n = 10
# plus = 0
# i = 1
# while i <= n :
#     plus += i
#     i += 1
# print("total sum=", plus)

# n = 5
# fact = 1
# i = 1
# while i <= n:
#     fact *= i
#     i += 1
# print("factorial is :", fact)

# n = 4
# fact = 1
# for i in range(1, n+1):
#     fact *= i

# print("fact is :", fact)

# def calc_sum(a, b):
#     return a - b

# sub = calc_sum(16, 6)
# print(sub)

# def string():
#     print("hello")

# string()

# def num(a, b, c):
#     return(a + b + c) / 3

# val = num(2, 3, 4)
# print(val)

# num = [1, 2, 3, 4, 5]
# int = [1, 1, 1, 1, 1, 1, 1, 1,]
# def val(list):
#     print(len(list))
# val(num)
# val(int)

# name = ["name", "shaikh", "naomaan", "mubinoddin"]
# def val(list):
#     for item in list:
#         print(item, end=" ")

# val(name)


# def val(n):
#     fact = 1
#     for i in range(1, n+1):
#         fact *= i
#     print(fact)

# val(4)

# def conver(usd_val):
#     ind_val = usd_val * 83
#     print(usd_val, "usd=", ind_val, "ind")
# conver(10)
# def val(n):
#     if(n % 2 == 0):
#         print("even")
#     else:
#         print("odd")
# val(4)
# def show(n):
#     if(n == 0):
#         return 0
#     return show(n-1) + n
# print(show(5))
# def show(n):
#     if(n == 1):
#         return 1
#     return show(n-1)*n
# print(show(4))

# def num(n):
#     if(n == 0):
#         return 0
#     return num(n-1)+n
# print(num(10))

# ele = [1, 2, 3, 4, 5]
# def val(list, i=0):
#         if(i == len(list)):
#             return 
#         print(list[i])
#         val(list, i+1)        
# val(ele)

           