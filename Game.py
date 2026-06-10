print("Welcome to Hangman!")
from pics import HANGMANPICS
import random
import level

lev = input(('Choose your level: "Easy", "Medium" or "Hard": ').lower())

if lev == "easy":
    words = level.easy
elif lev == "medium":
    words = level.medium
else:
    words = level.hard

word = random.choice(words)
# print(word)
placeholder = ""

for i in word:
    placeholder += "_"

print(placeholder)
x = 0
correct = []
incorrect = []
display = placeholder
lives = 6
def gameover():
    if x == 6 or "_" not in display:
        return True
    else:
        return False

while gameover() == False:
    guess = input("Guess a letter: ").lower()

    if guess in correct or guess in incorrect:
        print("You have already guess this letter.")
        continue

    if guess in word:
        if guess not in correct:
            correct.append(guess)
    else:
        if guess not in incorrect:
            incorrect.append(guess)
            x += 1
            lives -= 1

    display = ""

    for i in word:
        if i == guess: 
            display += i
        elif i in correct:
            display += i
        else:
            display += "_"

    print(HANGMANPICS[x])
    print(display)
    print(f"{lives} lives remaining!")
    capc = [c.upper() for c in correct]
    capi = [p.upper() for p in incorrect]
    print(f"Correct Guesses: {sorted(capc)}")
    print(f"Incorrect Guesses: {sorted(capi)}")

if x == 6:
    word = word.upper()
    print(f"You are out of lives! You lost. The word was {word}")
else:
    word = word.upper()
    print(f"You won! The word was {word}")
