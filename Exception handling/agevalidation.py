try:
    age=15
    if age<18:
        raise ValueError("Not vaild age")
    print("Eligible")
except ValueError as e:
    print("Error:",e)
else:
    print("Access granted")