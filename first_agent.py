from datetime import datetime


def greet(message):
    word=message.lower().strip()


    if "time" in word :
        return "tell_time"
    if "hello" in word or "hi" in word:
        return "greet"
    if "bye" in word:
        return "stope"
    if "joke" in word :
         return "provide_joke"

def action(act):
    if act =="greet":
        return("hello i am your first Agent")
    if act =="tell_time":
        return "The time is " + datetime.now().strftime("%H:%M")
    if act =="provide_joke":
         return """Teacher: Why are you late to school?

              Student: Because of the sign on the road.

             Teacher: What sign?

             Student: School Ahead, Go Slow! """
    if act =="stope":
        return "good-bye"

    return "sorry i cant do that"

def main():
    print("hello agent is runnig Type >>> Bye to Stop the Agent")

    while True:
        message=input("type Here >> : ")
        message_action=greet(message)
        if message_action=="stope":
                    break
        Act=action(message_action)
        print("Agent >> ", Act)


if __name__=="__main__":
     main()
        





    