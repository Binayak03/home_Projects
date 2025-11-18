name = input("What is your name? ")
print("Welcome " + name + " to 'Choose Your Adventure'!")
answer = input("you are on a dirt road, it has come to an end and you can go left or right. which way do you like to go?")
if answer.lower() == "left":
    answer = input("you have chosen left and have come to a river. Now you can walk around it or swim across. type walk to walk around and swim to swim across ")
    if answer.lower() == "swim":
        print("You swam across and were eaten by an alligator. Game over.")

    elif answer.lower() == "walk":
        print("You walked for many miles, ran out of water and lost the game.")

    else: 
        print("Not a valid option. You lose.")
elif answer.lower() == "right":
    answer = input("you come to a bridge, it looks wobbly. Do you want to cross it or head back (cross/back)?  ")
    if answer.lower() == "cross":
        print("You crossed the bridge and found a treasure chest full of gold! You win!")
    elif answer.lower() == "back":
        print("You went back and got lost in the wilderness. Game over.")
    else:
        print("Not a valid option. You lose.")
    
else:
    print("Not a valid option. You lose.")

print("Thanks for playing " + name + "!")