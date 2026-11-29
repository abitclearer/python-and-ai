# a number guessing game: Python picks a secret number from 1 to 100
# (the Output below is one sample run: your secret number will be different)
import random

secret = random.randint(1, 100)   # both ends included: 1 and 100 can come up

while True:
    guess = int(input("Your guess: "))
    if guess > secret:
        print("Too big!")
    elif guess < secret:
        print("Too small!")
    else:
        print("You got it!")
        break   # the right guess: leave the loop

print(f"The number was {secret}")

# Output (input: 50 | 75 | 88 | 94 | 97 | 95 | 96):
# Your guess: 50
# Too small!
# Your guess: 75
# Too small!
# Your guess: 88
# Too small!
# Your guess: 94
# Too small!
# Your guess: 97
# Too big!
# Your guess: 95
# Too small!
# Your guess: 96
# You got it!
# The number was 96
