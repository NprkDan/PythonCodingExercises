#guessing game 
import random
print("Welcome to the Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

Number_to_guess = random.randint(1, 100)
guess = int(input("Take a guess: "))
while guess != Number_to_guess:
    if guess > Number_to_guess:
        print("High! Try again.")
    else:
        print("low! Try again.")
    guess = int(input("Take a guess: "))
print("Congratulations! You guessed the number correctly!")