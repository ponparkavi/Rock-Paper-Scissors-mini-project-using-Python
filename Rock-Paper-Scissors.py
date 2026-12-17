import random 

choices = ["rock","paper","scissors"]
while True:
    computer = random.choice(choices)

    user = input("Enter rock, paper or scissors :")
    print("computer : ",computer)
    if user == "exit": 
        break
    elif user not in choices:
        print("Invalid Choice!")
        continue
    elif user == computer:
        print("It's a Tie!")
    elif (user =="Scissors" and computer =="paper") or (user=="paper" and computer =="rock") or (user=="rock" and computer =="scissors"):
        print("You Win!... :)..!!")
    else:
        print("Computer Win!... :(.. !!")
    