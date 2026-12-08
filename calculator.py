print("welcome to the calculator")




first_number=float(input("add your First number >> "))
second_number=float(input("add your second number >> "))
operation_input=input("what you want to do + , - , * , / >> ")


if operation_input =="+":
    print(f"the output is >> {first_number + second_number}")
elif operation_input =="-":
    print(f"the output is >> {first_number - second_number}")
elif operation_input =="*":
    print(f"the output is >> {first_number * second_number}")
elif operation_input =="/":
    if second_number == 0:
        print("Zero se divide nahi ho sakta!")
    else:
        print(f"the output is >> {first_number / second_number}")
else :
    print("Sorry wrong input")