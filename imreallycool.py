user_input=str(input("Are you shutting down the program?"))
def shutdown(user_input):
    if user_input == "Yes":
        return "Shutting down"
    elif user_input == "No":
        return "Abort shut down"
    else:
        return "Sorry"
print(f"{shutdown}")