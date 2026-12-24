import random

from hangman_words import word_list
from hangman_art import stages , logo

lives = 6


chosen_word = random.choice(word_list)


placeholder = ""
word_length = len(chosen_word)

for position in range(word_length):
    placeholder += "_"

display = placeholder

game_over = False
correct_letters = []

while not game_over:

    print(logo)
    print(f"****************************{lives}/6 LIVES LEFT****************************")
    print("Word to guess: " + " ".join(display))
    print(stages[lives])

    guess = input("Guess a letter: ").lower()


    if guess in correct_letters:
        print(f"You've already guessed {guess}")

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
        print(f"you guessed {guess} , that's not in theword. you LOSE a life")

    if "_" not in display:
        game_over = True
        print("Word to guess: " + " ".join(display))
        print(stages[lives])
        print("************** YOU WIN **************")

    elif lives == 0:
        game_over = True
        print(f"IT WAS {chosen_word}! YOU LOSE")
        print(stages[lives])

