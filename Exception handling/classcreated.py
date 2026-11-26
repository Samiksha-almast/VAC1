#A custom execption in execution class:
# syntax:class MyCustomException(Exception):
#     pass

class InvalidAgeError(Exception):
    pass
try:
    age=15
    if age<18:
        raise ValueError("Not vaild age")
    print("Eligible")
# except ValueError as e:
#     print("Error:",e)
finally:
    print("Access granted")
#try block ko except block chahiye rehta hai ..... 
#aur agr except block naa rahe to program kaha khatam ho rha hai wo pta chl jata hai 
#try block ke baad hume directly except block likhna padta hai.... 
# agr uske beechme hum function tk likhte hai to bhi wo error generate krta hai 