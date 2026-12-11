# name = "karan agarwal"
# age = 32
# price = 10012313.50
# email = "karanagarwaal@gmail.com"
# old= False
# print(name, age, price, email, old)


# a = 10
# b = 20

# # sum = a + b
# # print(sum)

# # diff = a - b 
# # muilt = a * b
# # divide = a / b
# # reminder = a % b
# # power = a ** b
# # print(sum , diff , muilt , divide, reminder, power)

# print(a == b)
# print(a != b)
# print(a > b)
# print(a < b)
# print(a >= b)
# print(a <= b)
# print(a is b)
# print(a is not b)
# print(a in [10, 20, 30])
# print(a not in [10, 20, 30])

# num = 5
# num /= 10
# print("num :", num)  

# # # # # # #loical operators 
# a=60
# b=30

# print(a > b and a < 100)
# print(a > b or a < 100)
# print(not(a < b and a < 100))

# # # # # # # type conversion
# a = float("4")
# b = 5.3        

# print(type(a+b), a+b)

# input1 = input("Enter a number : ")
# input2 = input("Enter a number : ")
# sum = int(input1) + int(input2)
# print(type(sum), sum)

# side = int(input("Enter the side of square : "))
# area = side * side  
# print(type(area), area)

# input1 = float(input("Enter the value : "))
# input2 = float(input("Enter the value : "))
# average= (input1 + input2) / 2
# print(type(average), average)



# input1 = input("Enter your name : ")
# print("Hello " + input1 + " Welcome to python programming")
# Age = input("Enter your age : ")
# Age = int(Age)
# if Age >= 18:
#     print(type(Age), "Hello", Age, "You are eligible to vote")
# else:
#     print(type(Age), "Hello", Age, "You are not eligible to vote")   

# # # # # # a = 10.3
# # # # # # b = 20.5
# # # # # Num1 = int(input("Enter a number : "))
# # # # # num2 = int(input("Enter another number : "))

# # # # # print(type (Num1),type (num2), "sum =", (Num1 + num2), "diff =", (Num1 - num2), "muilt =", (Num1 * num2), "divide =", (Num1 / num2), "reminder =", (Num1 % num2), "power =", (Num1 ** num2))
# str1 = "Hello Web Development"
# str2 = "world of Python"

# str3 = str1 + " " + str2
# print(type(str3), len(str3), str3)

# slicing
# str = "karan agarwal"
# print(str[-8:-2])

# str = "karan agarwal You are eligible to vote"
# print(str.endswith("vot"))

# str = input("Enter a string : ")
# print(len(str), str.capitalize(), "\n", str.replace("a", "y"), "\n", str.find("with"), str.count("g"), str.endswith("Development"))

# # # # # String Functions
# # # # str1 = "karan agarwal eb Development: $$$Start with Flask → move to Django or FastAPI"
# # # # # print(str.endswith("Development")).
# # # # # print(str.capitalize())
# # # # # print(str.replace("o", "y"))
# # # # # print(str.find ("with"))
# # # # # print(str.count("g"))

# # # # # practice question
# # # # # Question1-
# # # # # Name = input("Enter your name : ")
# # # # # print(len(Name))

# # # # #Question 2-  
# # # # # str = "learn $ syntax & basics: v$ariables,$ data types, $control $flow,"
# # # # # print (str1.count ("$"))

# # # # # Conditional Statements

# # # # # age = int(input("Enter your age : "))

# # # # # if (age >= 18):

# # # # #     print("You are eligible to vote and able apply for license")
# # # # # else: 
# # # # #     print("You are not eligible to vote and not able apply for license")

# # # # # light= "red"

# # # # # if light == "green":
# # # # #     print("You can go") 
# # # # # elif(light == "yellow"):
# # # # #     print("You should wait")    
# # # # # elif(light == "red"):
# # # # #     print("You should stop")

# # # # # Question for Conditional Statements

# # # # # # Question 1-

# Marks=int(input("Enter your marks : "))

# if (Marks >= 90):
#     print(type (Marks), Marks, "Your grade is A")
# elif (Marks >= 80):
#     print(type (Marks), Marks, "Your grade is B")
# elif (Marks >= 70):
#     print(type (Marks), Marks, "Your grade is C")
# elif (Marks >= 60):
#     print(type (Marks), Marks, "Your grade is D")
# else:    
#     print(type (Marks), Marks, "You are Fail")    

# num = input("Enter a number : ")
# if (int(num) % 2 == 0):
#     print(type(num), num, "The number is Even")      
# else:
#     print(type(num), num, "The number is Odd")

# # # Question 2

# # # Number = int(input("Enter a number : "))

# # # if (Number % 2 == 0):
# # #     print(type (Number), "The number is Even")      
# # # else:
# # #     print(type (Number), "The number is Odd")  

# # # Question 3

# Num1 = int(input("Enter the 1st number : "))
# Num2 = int(input("Enter the 2nd number : "))
# Num3 = float(input("Enter the 3rd number : "))

# if (Num1 > Num2 and Num1 > Num3):
#     print("The 1st number is greater")
# elif (Num2 > Num1 and Num2 > Num3):
#     print("The 2nd number is greater")
# else:
#     print("The 3rd number is greater") 

# # # # Question 4

# Number = int(input("Enter a number : "))

# if Number % 7 == 0:
#     print("The number is divisible by 7")
# else:
#     print("The number is not divisible by 7")   

# # # List in Python
# # # Students = [input("Enter student name : "), input("Enter Emp ID : "), input("Enter Email ID : ")]
# # # print(Students)

# # # List Slicing

# # # Employee=["Karan", "Agarwal","226", "Delhi", "32", "karan.agarwal@example.com"]
# # # print(Employee[0:5])

# # # List Methods
# # # 1. list.appende

# # # Student = ["Karan", "Agarwal", "226", "Delhi", "32"]
# # # Student.append("India")
# # # print(Student)

# # # 2. List Sort ()
# # # Student = ["4", "9", "6", "8", "2"]

# # # Student.sort()
# # # print(Student)

# # # 4 List.Reverse
# # # Student = ["4", "9", "6", "8", "2"]

# # # Student.reverse()
# # # print(Student)

# # # 5. List.insert

# # # Student = ["4", "9", "6", "8", "2"]

# # # Student.insert(3, 23)
# # # print(Student)

# # # Tuple in Python

# # # Tuple = ("Karan", "Agarwal", "226", "Delhi", "32")

# # # Movie= input("Enter your favourite movie : ")
# # # movie2= input("Enter your 2nd favourite movie : ")
# # # movie3= input("Enter your 3rd favourite movie : ")

# # # list1 = [Movie, movie2, movie3]
# # # print(list1)


# # # Question 1
# # # palindrome 

# # list1 = ("m", "a", "d", "a", "m")
# # copy_list1 = list1.copy()
# # copy_list1.reverse()

# # if(copy_list1 == list1):
# #     print("The list is palindrome") 
# # else:
# # #     print("The list is not palindrome")    

# # grade=["C", "D", "A", "A", "B", "B", "A"] 
# # grade.sort()
# # print(grade)                                                                                                                                                                                                            
# # grade=grade.count("A")
# # print(grade)

# #  DIctionary in Python

# # Student_info = {
# #     "Name": "Karan Agarwal",
# #     "Subject": ["Python", "Java", "C++", "JavaScript"], 
# #     "Topics": ["Dictionay", "Set", "List", "Tuple"],
# #     "Emp ID": "226",
# #     "Email ID": "karan.agarwal@example.com",
# #     "marks": [85, 90, 78, 92, 88],
# #     "Gender": "Male",
# #     "Place": "Delhi",
# # }
# # Student_info["Name"] = "Karan Agarwaal"
# # # print(Student_info)

# # # Null Dictionary

# # Null_Dict = {}

# # print(Null_Dict)

# # student ={
# #     "Name": "Karan Agarwal",
# #     "Subject": {
# #         "python": "68",
# #         "java": "85",
# #         "C++": "78",
# #         "Json": "92"
# #     }
# #     }
# # print(student["Subject"]["java"])

# # Dict key
# # Student_info = {
# #     "Name": "Karan Agarwal",
# #     "Subject": { 
# #         "python": "68",
# #         "java": "85",
# #         "C++": "78",
# #         "Json": "92",
# #     }
# # }
# # print(Student_info.key())

# # # Dict. values

# # Student_info = {
# #     "Name": "Karan Agarwal",
# #     "Subject": { 
# #         "python": "68",
# #         "java": "85",
# #         "C++": "78",
# #         "Json": "92",
# #     }
# # }
# # print(Student_info.values())

# # # Dict.items

# # Student_info = {
# #     "Name": "Karan Agarwal",
# #     "Subject": { 
# #         "python": "68",
# #         "java": "85",
# #         "C++": "78",
# #         "Json": "92",
# #     }
# # }
# # pair=list(Student_info.items())
# # print(pair[1])

# # Dict.update

# # Student_info = {
# #     "Name": "Karan Agarwal",
# #     "Subject": { 
# #         "python": "68",
# #         "java": "85",
# #         "C++": "78",
# #         "Json": "92",
# #     }
# # }
# # Student_info.update({"Place": "Delhi", "age": "32"})
# # print(Student_info)

# # Sets in Python

# # collection = {1,2,2,6,9,"hello","world",3,4,5,6}

# # print(len(collection))

# # karan= set()

# # print(type(karan))

# # Set methods

# # collection = set()   
# # collection.add(1)
# # collection.add(2)
# # collection.add(3)
# # collection.add(("karan", "delhi", "32"))
# # collection.add(["Arjun", "Mumbai", "12"])
# # collection.add(9)

# # print(collection)
# # Set.remove
# # collection = set()   
# # collection.add(1)
# # collection.add(2)
# # collection.add(3)
# # collection.add(("karan", "delhi", "32"))
# # collection.add("Arjun")
# # collection.add(9)

# # collection.remove(9)
# # print(collection)
# # Set.clear
# # collection = set()   
# # collection.add(1)
# # collection.add(2)
# # collection.add(3)
# # collection.add(("karan", "delhi", "32"))
# # collection.add("Arjun")
# # collection.add(9)

# # collection.clear()
# # print(len(collection))

# # Set.Pop()
# # collection = {"Hello", "india", "latom", "reic"}
# # print(collection.pop())

# # # Set.union
# # set1 = {1,4,8,2,3}
# # set2 = {4,5,4,9,8}   
# # print(set1.union(set2))

# # Set.intersection
# # Set.union
# # set1 = {1,4,8,2,3}
# # set2 = {4,5,4,9,8}   
# # print(set1.intersection(set2))

# # Questions

# # Meaning = {
# #     "Table":("a piece of furniture", "list of facts & figurs"),
# #     "Cat": "a small animal"
# # }
# # print(Meaning)

# # Question 2

# # Subjects = {
# #     "Python", "java","c++", "Java","c++", "Java",
# #     "Python", "C"
    
# #     }
# # print(len(Subjects))

# # Question
# Subjects= {}

# chem = int(input("enter chemis:")),
# Subjects.update({"chemis": chem})

# physics = input("enter phy :" ),
# Subjects.update({"phy": physics})

# english = input("enter eng :")
# Subjects.update({"eng": english})

# OOPS Programming in Python

# class Student:
#     name = "Karan Agarwal"
#     age = 32

# s1 = Student()
# print(s1.name, s1.age)
# s2 = Student()
# print(s2.name, s2.age)

# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age  
#         self.school = "Delhi Public School"

# s1 = Student("Karan Agarwal", 32)
# print(s1.name, s1.age, s1.school)

# s2 = Student("Arjun Singh", 28)
# print(s2.name, s2.age, s2.school)

# S3 = Student("Ria Gupta", 30)
# print(S3.name, S3.age, S3.school)

# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def get_avg(self):
#         sum= 0
#         for val in self.marks:
#             sum += val

#         print("Average marks:", sum / len(self.marks))

# s1 = Student("Karan Agarwal", [85, 90, 78, 92, 88])
# s1.get_avg() 

# class bank_account:
#     def __init__(self, bal, acc_no):
#         self.balance = bal
#         self.account = acc_no

#     def debit(self, amount):
#         self.balance -= amount    
#         print("Rs.", amount, "was debited from your account")
#         print("Current balance:", self.balance)

#     def credit(self, amount):
#         self.balance += amount
#         print("Rs.", amount, "was credited to your account")
#         print("Current balance:", self.balance)

#     def get_balance(self):
#         return self.balance    

# acc1 = bank_account(100000, "123456774")
# acc1.debit(5000)
# acc1.credit(10000)
# acc1.credit(20000)
    
# input and output python file


      
# f = open("C:\\Users\\RIA GUPTA\\Documents\\Playwright Python\\demo.txt", "a")
# data = f.write("Hello, World! Welcome to Python programming. This is a demo file for testing file operations in Python.")
# print(type(data), data)
# f.close()   
# f = open("C:\\Users\\RIA GUPTA\\Downloads\\Password 123.txt", "r")
# data = f.read()
# print(data)
# f.close()

str = "I love Python!"
reversed_str = str[::-1]

print(str)
print(reversed_str)
 
str = "radio"
reversed_str = str[::-1]

if str == reversed_str:
    print("The string is a palindrome")
else:
    print("The string is not a palindrome")
print(reversed_str)

list = [1,2,3,4,5,6,7,5,6,7,8,9,10]

duplicates = []
for num in list:
    if list.count(num) > 1 and num not in duplicates:
        duplicates.append(num)

print("Duplicates:", duplicates)






















































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































