import random
user_wins = 0
computer_wins = 0
options = ['rock','paper','scissors']

while True:
    user_input = input("Type rock/paper/scissors or q to quit:").lower()
    if user_input=='q':
        break
    if user_input not in options:
        print("Please enter valid input" )
        continue
    random_number = random.randint(0,3)
    computer_pick = options[random_number]
    print("Computer picked", computer_pick + ".")

    if user_input == 'rock' and computer_pick == 'scissors':
        print("You win!")
        user_wins += 1
    elif user_input == 'scissors' and computer_pick == 'paper':
        print("you win!")
        user_wins +=1
    elif user_input == 'paper' and computer_pick == 'rock':
        print("you win!")
        user_wins +=1
    elif user_input == computer_pick:
        print("It's a tie!")
    else:
        print("Computer wins!")
        computer_wins +=1
        
print("You win: ", user_wins, "times.")
print("Computer wins: ", computer_wins, "times.")
print("Thanks for playing!")
    


