# done from jenny's lectures
import random
import hangman_stages
word_list=["apple", "banana","cherry", "date","beautiful","potato", "mango", "attitude", "aeroplane","gurbani","jasnoor"]
random_word=random.choice(word_list)

word=""
for i in random_word:
    j=i.replace(i,"_")
    word+=j

print("Let's Play Hangman!!")
print("You have only 6 lives, so try to guess the word within 6 attempts! Good Luck!!")
hidden_word=list(word)
print(hidden_word)

lives=6
game_over=False
while not game_over:
    guess=input("Guess a letter: ").lower()
    for position in range(len(random_word)):
        if random_word[position]==guess:
            hidden_word[position]=guess
    print(hidden_word)
    
    if guess not in random_word:
        lives-=1
        print(f"You guessed {guess} which is not present in the word, so you lose a live.\n Lives remaning:{lives}")
        if lives==0:
            game_over=True
            print("You lose!!")
    
    if '_' not in hidden_word:
        game_over=True
        print("You win!!")
    print(hangman_stages.stages[lives])