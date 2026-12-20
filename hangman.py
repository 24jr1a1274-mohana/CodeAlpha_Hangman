
import random

# List of predefined words
words = ["apple", "python", "college", "computer", "mobile"]

# Select a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
max_attempts = 6
wrong_guesses = 0

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")

# Game loop
while wrong_guesses < max_attempts:

    # Display the word with hidden letters
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses left:", max_attempts - wrong_guesses)
    print("Guessed letters:", guessed_letters)

    # Check whether the word is completed
    if "_" not in display_word:
        print("\nCongratulations! You won!")
        break

    # Get input from player
    guess = input("\nGuess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    # Check duplicate guesses
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    # Check whether the letter is correct
    if guess in secret_word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        wrong_guesses += 1

# Losing condition
if wrong_guesses == max_attempts:
    print("\nSorry! You lost the game.")
    print("The correct word was:", secret_word)

print("\nThank you for playing Hangman!")
