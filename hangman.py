import random

# Five predefined words
words = ["python", "apple", "school", "coding", "planet"]

word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("================================")
print("       HANGMAN GAME")
print("================================")
print("Guess the word one letter at a time.")
print("You have", max_wrong_guesses, "incorrect guesses allowed.\n")

while wrong_guesses < max_wrong_guesses:
    # Show guessed letters and blanks for letters not guessed yet
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)
    print("Guessed letters:", guessed_letters)
    print("Wrong guesses:", wrong_guesses, "/", max_wrong_guesses)

    guess = input("Enter one letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.\n")
        continue


    if guess in guessed_letters:
        print("You already guessed that letter. Try another one.\n")
        continue


    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!\n")
    else:
        wrong_guesses += 1
        print("Wrong guess!\n")

    # Check if all letters have been guessed
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You guessed the word:", word)
        print("YOU WIN!\n")
        break

else:
    print("You ran out of guesses!")
    print("The correct word was:", word)
    print("GAME OVER!\n")

print("Thanks for playing Hangman!")
