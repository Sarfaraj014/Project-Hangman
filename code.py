import random
import funfile
import os
import hangman
mylist=["phychology","physics","science","mathes","biology"]
random_word=random.choice(mylist)
print(random_word)
maxlife=6
blankspace="_"*len(random_word)

while True:
    os.system("clear")
    funfile.showlogo()
    hangman.drawhangman(maxlife)
    funfile.showblank(blankspace)
    userinput=input("\nenter the word : ")
    if userinput in random_word:
        blankspace,maxlife=funfile.fillblank(random_word,blankspace,userinput,maxlife)
        if blankspace==random_word:
            funfile.gamewon('Game Over!')
            break
        else:
            continue
    else:
        maxlife=maxlife-1
        if maxlife==0:
            print("you lost this game")
            break
    