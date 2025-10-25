#ValueError->Invalid conversion
#TypeError->Invalid operation(+,-,*,/)
#Index error->Out of range
#ZeroDivisionError->Division by zero
#SyntaxError
#IdentationError
#FileNotFoundError
#I/OError->Invalid Directory, File not found, SoftwareBug, HardwareIssue

# try:
#     a = int(input("Enter a number: "))
#     b = 20
#     print(a+b)
# except TypeError:
#     print("Invalid operation")
# except ValueError:
#     print("Invalid conversion")

#try-except block
try:
   x = 10/0
except ZeroDivisionError:
    print("Division by zero is not allowed")

#using else block
try:
    result = 10/2
except ZeroDivisionError:
    print("Error!")
else:
    print("Success:", result)

#using finally block
try:
    f = open("data.txt")
    data = f.read()
except FileNotFoundError:
    print("File not found")
finally:
    print("Closing file...")

#Raising exceptions manually
# age = int(input("Enter your age: "))
# if age < 18:
#     raise ValueError("Age must be 18 or older.")
# else:
#     print("Access granted.")