import random

words = ["python", "internship", "developer", "computer", "programming"]
word = random.choice(words)

guessed = []
attempts = 6

print(" Welcome to Hangman Game")

while attempts > 0:
    display = ""
    for ch in word:
        if ch in guessed:
            display += ch + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Attempts left:", attempts)

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print(" Enter only one letter")
        continue

    if guess in guessed:
        print(" Already guessed")
        continue

    guessed.append(guess)

    if guess not in word:
        attempts -= 1
        print(" Wrong guess")
    else:
        print(" Correct guess")

    if all(letter in guessed for letter in word):
        print("\n You won! Word was:", word)
        break
else:
    print("\n Game Over! Word was:", word)
