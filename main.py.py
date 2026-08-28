name = input("Enter your name:")
print("Welcome to Tehran funfair",name,"!")
age = int(input("How old are you?"))
if age < 6 :
    print("Sorry you have to play in kids area!")
else :
    print("Enjoy your time in Tehran funfair")

choice = input("Choose indoor or outdoor")
if choice == "indoor" :
    print("Your ticket is 12")
elif choice == "Outdoor":
    print("Your ticket is 16")
else:
    print("Start again to choose correct.")
