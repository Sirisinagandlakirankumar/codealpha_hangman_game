import random

# List of 5 predefined words
words = ["python", "program", "computer", "keyboard", "developer"]

# Pick a random word
word = random.choice(words)

guessed_letters = []      # all letters the player has tried
wrong_guesses = 0
max_wrong = 6

print("=== Welcome to Hangman! ===")
print(f"You can make up to {max_wrong} incorrect guesses.\n")

while wrong_guesses < max_wrong:
    # Build the display string, e.g. "p _ t h _ n"
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    print("Word:", display.strip())

    # Check for win
    if "_" not in display:
        print("\nCongratulations! You guessed the word:", word)
        break

    print("Guessed letters:", " ".join(guessed_letters))
    print(f"Wrong guesses left: {max_wrong - wrong_guesses}")

    # Get player input
    guess = input("Guess a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    # Check the guess
    if guess in word:
        print("Good guess!\n")
    else:
        wrong_guesses += 1
        print("Wrong guess!\n")

else:
    # Runs only if the loop ended without 'break' (player lost)
    print("Game over! The word was:", word)