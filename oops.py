class student:
    # constructor -> function -> initialize object attributes
    #it is called when an object is created
    def __init__(self, student_name, Enrollment_number, grade, age):
        self.student_name = student_name
        self.Enrollment_number = Enrollment_number
        self.grade = grade
        self.age = age

    def print_details(self):
        print(f"Student Name: {self.student_name}")
        print(f"Enrollment Number: {self.Enrollment_number}")
        print(f"Grade: {self.grade}")
        print(f"Age: {self.age}\n")

# creating objects
Alice = student("Alice", 1234, "A", 20)
Bob = student("Bob", 1111, "B", 23)
Charlie = student("Charlie", 1234, "A", 21)
David = student("David", 123, "C", 22)
Enid = student("Enid", 1112, "B", 22)

# calling method for each object
Alice.print_details()
Bob.print_details()
Charlie.print_details()
David.print_details()
Enid.print_details()

#create atm class (name,ac_no,balance), check balance, deposit, withdraw
class ATM:
    def __init__(self, name, ac_no, balance=0):
        self.name = name
        self.ac_no = ac_no
        self.balance = balance

    def check_balance(self):
        print(f"Balance: ₹{self.balance}")

    def deposit(self, amount):
        self.balance += amount
        print(f"₹{amount} deposited. New balance: ₹{self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"₹{amount} withdrawn. Remaining balance: ₹{self.balance}")
       
Harshika = ATM("Harshika", 12345, 5000)
Harshika.check_balance()
Harshika.withdraw(100)
Harshika.deposit(1000)
Harshika.check_balance()

class IBM(ATM):
        def __init__(self, name, ac_no, balance=0, interest_rate=0.05):
            super().__init__(name, ac_no, balance)
            self.interest_rate = interest_rate

        def withdrawal(self, withdraw_amt):
            if withdraw_amt+100>self.balance:
                print(f"Insufficient Balance, Available balance: ₹{self.balance}")
            elif self.balance>=withdraw_amt+100:
                self.balance=self.balance-withdraw_amt-100
                print(f"Withdraw successful, updated balance : {self.balance}")
        
        def deposit(self, deposit_amt):
            if deposit_amt>10000:
                self.balance=self.balance+deposit_amt-100
                print(f"Deposited successfully, Updated balance : {self.balance}")
            else:
                self.balance=self.balance+deposit_amt
                print(f"Deposit successful, updated balance : {self.balance}")
Alice = IBM("Alice", 12345, 5000)
Alice.check_balance()
Alice.withdraw(100)
Alice.deposit(1000)
Alice.check_balance()

#using private attributes
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance  # private attribute

    def deposit(self, amount):
            self.__balance += amount

    def get_balance(self):
        return self.__balance

acct = BankAccount(1000)
acct.deposit(500)
print(acct.get_balance()) 
#__balance is not directly accessible outside the class.

#inheritance
class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

d = Dog()
d.speak()  # inherited method
d.bark()   # child's own method

#constructor in inheritance
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)  # call parent constructor
        self.model = model
c=Car("Toyota", "Carmy")
print(c.brand,c.model)  # inherited attribute

#Polymorphism
class Bird:
    def sound(self):
        print("Chirp")
class Cat:
    def sound(self):
        print("Meow")
def make_sound(animal):
    animal.sound()
b = Bird()
c = Cat()
make_sound(b)  
make_sound(c)  

#method overriding (run-time polymorphism)
class Parent:
    def show(self):
        print("Parent's method")

class Child(Parent):
    def show(self):
        print("Child's method")

obj = Child()
obj.show()  # calls Child's method

#operator overloading (compile-time polymorphism)
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)
p1 = Point(7, 5)
p2 = Point(3, 4)
p3 = p1 + p2 
print(p3.x, p3.y)

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)
p1 = Point(7, 5)
p2 = Point(3, 4)
p3 = p1 - p2 
print(p3.x, p3.y)

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __mul__(self, other):
        return Point(self.x * other.x, self.y * other.y)
p1 = Point(7, 5)
p2 = Point(3, 4)
p3 = p1 * p2 
print(p3.x, p3.y)

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __truediv__(self, other):
        return Point(self.x / other.x, self.y / other.y)
p1 = Point(7, 5)
p2 = Point(3, 4)
p3 = p1 / p2 
print(p3.x, p3.y)