
import random

from hangman_words import word_list
from hangman_art import stages, logo

if "__terminal__" in locals():
    __terminal__.resize(140, 35)

lives = 6
chosen_word = random.choice(word_list)

display = "_" * len(chosen_word)
game_over = False
correct_letters = []

print(logo)
print("Welcome to Hangman!")

while not game_over:

    print()
    print(f"****************************{lives}/6 LIVES LEFT****************************")
    print("Word to guess: " + " ".join(display))
    print(stages[lives])

    guess = await input("Guess a letter: ")
    guess = guess.lower()

    if guess in correct_letters:
        print(f"You've already guessed {guess}")
        continue

    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    if guess not in chosen_word:
        lives -= 1
        print(f"You guessed {guess}, that's not in the word. You lose a life.")

    if "_" not in display:
        game_over = True
        print("Word to guess: " + " ".join(display))
        print(stages[lives])
        print("************** YOU WIN **************")

    elif lives == 0:
        game_over = True
        print(f"IT WAS {chosen_word}! YOU LOSE")
        print(stages[lives])
