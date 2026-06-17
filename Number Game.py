import random
playing = True
number = str(random.randint(0,9))

print("I will generate a number 0 to 9, you must guess one at a time")
print("The game ends when you get 1 car")

while playing:
    guess = input("Your guess here:  \n")
    if number == guess:
        print("You win the game")
        print("The number was",number)
        break

    else:
        print("You are a loser hahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahahah. \n")