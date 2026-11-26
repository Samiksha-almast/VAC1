print("Program started")
print("Wait for a sec")
try:
    num=int(input("Enter a number:"))
    result=100/num
    print("Result:",result)
except ValueError:
    print("Invalid input")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Program executed successfully")
    #agar sub sahi raha to else block call honga pr except block nhi ..... 
        # #aur agr koi error/exception occur hu/aaye to except block hi run honga aur else run nhi honga
finally:
    print("This is mandotary block")
    #ye block har baar execute honga