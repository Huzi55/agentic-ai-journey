print("welcome to the TO DO LIST app")

list_items=[]

while True:
    print("press 1 for adding the task\n press 2 for updating the task\n press 3 for removing or deleting the task\n press 4 to see the task\n press 5 for exit")
    user_input=input("Porvide your input here >> ")
    if not user_input.isdigit():
        print("please enter only number")
        continue
    user_input=int(user_input)

    if user_input == 1:
        range_of_task=input("how many task you want to add > ")
        adding_the_task=input("add the task >> ").lower().strip()
        list_items.append(adding_the_task)
        print("task has been added")
    elif user_input ==2:
        print("here is your task lsit")
        for i,j in enumerate(list_items):
            print(i,">>",j)
        existing_items_input=input("Enter the existing item name >> ").lower().strip()
        if existing_items_input in list_items:
            index_find=list_items.index(existing_items_input)
            new_task=input(f"enter the task you wants to update with existig itme >> {list_items[index_find]} >> type Here : ").lower().strip()
            list_items[index_find]=new_task
            print("task updated")
        else:
            print("sorry the enter task can not be find in a your task list")
    elif user_input == 3 :
        for i,j in enumerate(list_items):
            print(i,">>",j)
        removing_item_input=input("enter the item name you want to remove : ").lower().strip()
        if removing_item_input in list_items:
            confirm_input=input(f"do you relly want to remove this task {removing_item_input} Type 'Yes'/'No' >> ").lower().strip()
            if confirm_input == "yes":
                   list_items.remove(removing_item_input)
                   print("Remove sucessfully")
            elif confirm_input:
                print("Item wont be removed")
            else:
                print("only enterd Yes or NO")
        else:
            print("enterd item not found")
    elif user_input == 4:
        for i,j in enumerate(list_items):
            print(i,">>",j)

    elif user_input == 5:
        print("thank you for using our app")
        break
    else:
        print("invalid input")




