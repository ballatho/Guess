import random

rando = random.randint(1, 10)
guess = input("Guess a number between 1 and 10: ")
guess = int(guess)

if guess == rando:
    print("You got something right for once in your life!")
else:
    print("Loser!! You only have two tries. Do me a favor and actually use your brain.")
    guess = input("Guess a number between 1 and 10: ")
    guess = int(guess)
    if guess == rando:
        print("You got something right for once in your life!")
    else:
        print("Man.. again? You're really bumming me out with this... you have one try left, this is starting to get boring?")
        guess = input("Guess a number between 1 and 10: ")
        guess = int(guess)
        if guess == rando:
            print("YOU ACTUALLY DID IT?? THAT'S AMAZING IM GOING HOME TO MY WIFE AND KIDS!!")
        else:
            print("Get out. just... just get out, This is my job and my job sucks, I have to waste my time on people like you, leave. get out.")

print("Game Over")