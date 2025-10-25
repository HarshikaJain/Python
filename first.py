print("Hello World")
print("first")
print("second")
print(True)
print(False)
print(123)

#python comments
#Datatypes:
#String
#Integer
#Float
#Boolean
#List
#Tuple
#Dictionary
#Set
#NoneType
#Complex
#Bytes
#Bytearray
#Range
#Frozenset
#Memoryview

#Function
def greet():
    print("Hello World")
greet()

a = 10 #global variable -> can be accessed anywhere throughout the program
def grreet2():
    t = 5 #local variable -> can be accessed only within the function
    print(a,t)
grreet2()
# print(t) #local variable cannot be accessed outside the function

#arguments & parameters
def sum(a,b):
    print(a+b)
sum(5,6)

def subtract(a,b):
    print(a-b)
subtract(10,5)

def multiply(a,b):
    print(a*b)
multiply(5,6)

def divide(a,b):
    print(a/b)
divide(10,2)

#returning functions
def modulus(a,b):
    return a%b
print(modulus(10,5))

def expontent(a,b):
    return a**b
print(expontent(2,3))

#lists ->[]
#mixed datatypes
#allows duplicates
#mutable(can reassign values)
#ordered(They have index values)
list = [1,2,"abc",True]
print(list)
print(type(list)) #type()-> returns datatype
print(list[0])
list[1] = "Govinthan"
print(list)
list.append("Last element")
print(list)
list2 = ["this","is","second","list"]
list.extend(list2)
list.insert(1,"first elemnet")
print(list)
list.clear() #removes all elements

#index -1 refers to last item

#tuples ->()
#mixed datatypes
#allow duplicates
#immutable(cannot reassign values)
#ordered(They have index values)
#empty tuple
tup = (1,2,"three")
print(tup)
print(type(tup))
print(tup[1])
# tup[0] = 1 -> Tuples are immutable
#since they're immutable, so they have higher security from data integrity
print(len(tup))
tup1 = (1,2,3,1)
tup2 = (4,5,6)
print(tup1+tup2)
print(tup1*2)
print(tup2.count(1)) #repetition
print(tup2.index(4)) #to find index position

#Sets ->{}
#mixed datatypes
#no duplicates
#partially mutable(can reassign values)
#unordered(no index values)
#empty set
a = {"A","B","C","A"}
print(a)
print(type(a))
#using curly braces
my_set = {1,2,3,4}
#using set() function
another_set = set([4,5,6])
another_set.clear()
print(another_set)
#Empty set (use set(), not{})
a.add(10)
a.remove("B")
a.discard("D")

#arrays ->[]
#mixd datatypes
#allow duplicates
#mutable(can reassign values)
#ordered(They have index values)
a = [1,2,3,4]
b = a.copy()
a.pop()
print(a)
print(b)

A = {1,2,3,4}
B = {3,4,5,6}
print(A|B)
print(A.union(B))
print(A&B)
print(A.intersection(B))
print(A-B)
print(A.difference(B))
print(B-A)
print(B.difference(A))
print(A^B)
print(A.symmetric_difference(B))

x = frozenset([1,2,3,4]) #immuable set
print(x)
#x.remove & x.add does't work due to immutable

#Dictionary ->{}
#mixed datatypes
#no duplicates, keys should be unique
#mutable(can reassign values)
#unordered(no index values)
#key-value pairs
dict = {"Name":"Govinthan","Subject":"Python","isTrainer":True,"Enrollmentnumber":1234}
print(dict)
print(type(dict))
print(dict["Name"])
print(dict["Subject"]) #accessing via keys
dict["Name"] = "Jashwa" #modifying via keys
print(dict)
dict2 = {"Name":"Sanyuktha","Subject":"Html/Css","Enrollment_Number":1111,"Laptop":"Macbook","cpu":"m4"}
dict.update(dict2) #merging two dictionaries
print(dict)
del dict["Name"]
dict.pop("Enrollment_Number")
print(dict)
dict.clear()
print(dict)
list1 = [1,2,34]
list1.clear()
print(list1)
tup = ()
print(tup)
set1 = {"A","B","C"}
set1.clear()
print(set1)

dict = {"Name":["govi","gunjan","jashwa","Sanyutha","Aridam"],"laptop":{"cpu":"Ryzen 9","Gpu":"RTX 5070ti","Ram":32},"Price":(130000,160000,170000)}
print(dict)
print(dict["Name"][2])
print(dict["Name"][3])
print(dict["laptop"]["cpu"])
print(dict["laptop"]["Ram"])
print(dict["Price"][1])

#Strings ->''
alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
print(alpha)
print(type(alpha))
multilinstr = ''' First line
Second line
Third line'''
print(multilinstr)
#slicing ->[start:stop+1]
print(alpha[3:6]) 
print(alpha[1:4])
print(alpha[-3:])
print(alpha[-6:])
print(alpha[10:14])
print(alpha[1]) 
print(alpha.lower())
print(alpha.upper())
print(alpha.title())
str = "  string  "
print(str.strip()) #removes whitespaces
print(str.replace("s","S"))
#convert a string to a list -> split()
print(str.split(","))
list=["1","2","3","4"]
#list to string -> join()
str2="".join(list)
print(str2)
print(alpha.find("z"))
print(alpha.count("A"))
print(alpha.startswith("ABCDE"))
print(alpha.endswith("XYZ"))

#Loops
#if-else
grade = 85
if grade >= 90:
    print("A Grade")
elif grade >= 80:
    print("B Grade")
elif grade >= 70:
    print("C Grade")
else:
    print("Fail")

#while loop
count = 1
while count <= 5:
    print("Count is:",count)
    count += 1

#for loop
for i in range(1,6):
    print(i)
#loop over a string
for char in "Hello":
    print(char)

#Immutable Global
count = 0
def inc():
    global count
    count += 1
inc()
print(count)

#Break Statement
for i in range(1,10):
    if i == 5:
        break
    print(i)

#Continue Statement
for i in range(1,6):
    if i == 3:
        continue
    print(i)

#Pass Statement
for i in range(5):
        pass
def future_function():
    pass # code to be added later

#WAP to check whether the number is positive, negative or zero
# num = int(input("Enter a number: "))
# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")

#Create a loop that skips multiples of 3
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print(i)

#Create a loop to stop the loop if user inputs a negative number
# while True:
#     num = int(input("Enter a number: "))
#     if num < 0:
#         print("Loop stopped.")
#         break
#     print("You entered:", num)

#Importing a another file/module
# import calculator
# calculator.add(5,6)
# calculator.subtract(10,5)
# calculator.multiply(5,6)    
# calculator.divide(10,2)
# calculator.modulus(10,5)
# calculator.exponent(2,3)

def greet(Trainer,student): 
    print("Good afternoon",Trainer)
    print("Welcome",student)
greet(student="Alice",Trainer="Govinthan") #positional & keywords arguments 

#variable length arguments
def greet(*args):
    print(type(args))
    print(args)
    for i in args:
        print(i)
greet(1,2,3,4,5,"six","seven",8,9,True,10000,20,23,40)

def greet(**kwargs):
    for i in kwargs.keys():
        print(i)
    for i in kwargs.values():
        print(i)
    for key,value in kwargs.items():
        print(key,value)
greet(Trainer="Govinthan",Student1="Alice",Student2="Bob",Student3="Charlie",Student4="David",Student5="Enid")

#WAP to calculate factorial of a number 
def factorial(n):
    return 1 if n == 0 else n * factorial(n - 1)
print(factorial(5))  

#Create a function with default & keyword  arguments
def greet(name, msg="Good Morning"):
    print(f"{msg}, {name}!")
greet("Harshika")
greet("Harshika", msg="Have a nice day")

#Use the math module to calculate the area of a circle
import math
def area_circle(r):
    return math.pi * r ** 2
print(area_circle(5))

#Create a custom module that contains basic a calculator with add, substract, multiply & division functions
import calculator as c
print(c.add(10, 5))
print(c.sub(10, 5))
print(c.mul(10, 5))
print(c.div(10, 5))

