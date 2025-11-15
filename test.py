import random

word = ["python", "java","Programming", "javascript","cybersecurity"]

word = random.choice(word)
gussed_word = []
tries = 6

print("Welcome to the Word Guessing Game!")
print("Guess the word, one letter at a time.")

while tries > 0:
    display_word = ""
    for letter in word:
        if letter in gussed_word:
            display_word += letter
        else:
            display_word += "*"

    print("\nWord: ", display_word)
    print(f"wrong tries left: {tries}")

    if "*" not in display_word:
        print("Congratulations! You've guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in gussed_word:
        print("You've already guessed that letter. Try again.")
        continue

    gussed_word.append(guess)

    if guess in word:
        print("Wow! that's Good guess!")
    else:
        print("ooh no that's a Wrong guess.")
        tries -= 1

if tries == 0:
    print("Sorry, you've run out of tries. Game Over! The word was:", word)