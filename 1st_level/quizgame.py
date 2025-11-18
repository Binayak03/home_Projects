print("Welcome to the quiz game")

playing = input("Do you want to play? (yes/no): ")

if playing.lower() != 'yes':
    quit()

print("Okay! Let's play :)")
score = 0


answer = input("What does the CPU stand for? ")
if answer.lower() == 'central processing unit':
    print("Correct!")
    score+=1
else:
    print("Incorrect! The correct answer is Central Processing Unit.")


answer = input("What does the GPU stand for? ")
if answer.lower() == 'graphics processing unit':
    print("Correct!")
    score+=1

else:
    print("Incorrect! The correct answer is graphics Processing Unit.")


print("You got " + str(score) + " questions correct!")