import random
random_number=random.randint(1,10)

print("==== < welcome to the number gussing game > =====")

attemp=0


while True:
    user_input=input("Enter the number to win the game {enter Exit to exit the game}").lower().strip()
    attemp +=1
    if user_input =="exit":
        print("bye")
        break

    guess_number=int(user_input)

    if guess_number == random_number:
        print(f"horra you win in total attempt {attemp}")
        break
    elif guess_number > random_number:
        print("too high")

    elif guess_number < random_number:
        print("too low")
    else:
        print("not matched")






   