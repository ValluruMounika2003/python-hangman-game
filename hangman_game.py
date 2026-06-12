import random

print("Welcome to the Hangman Game")

stages = [
'''
  +---+
  |   |
      |
      |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
'''
]

hangman_word = ["game", "book", "tree", "water"]

chosen_word = random.choice(hangman_word)

lives = 6

display = []

for letter in chosen_word:
    display.append("_")

game_over = False

while not game_over:

    print("\n" + " ".join(display))

    guess = input("Guess a letter: ").lower()

    for position in range(len(chosen_word)):
        letter = chosen_word[position]

        if letter == guess:
            display[position] = guess

    if guess not in chosen_word:
        lives -= 1

        print("Wrong Guess!")
        print(stages[6 - lives])

    if "_" not in display:
        game_over = True
        print("\nYou Win!")
        print("The word was:", chosen_word)

    if lives == 0:
        game_over = True
        print("\nYou Lose!")
        print("The word was:", chosen_word)


