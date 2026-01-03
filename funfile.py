def showblank(word):
    for i in word:
        print(i,end=' ')
def fillblank(Word,blanspace,usinp,maxtry):
    if usinp in blanspace:
        maxtry=maxtry-1
    for i in range(0,len(Word)):
        if usinp==Word[i]:
            blanspace=blanspace[ :i]+usinp+blanspace[i+1: ]
    return(blanspace,maxtry)
def gamewon(string):
    print(string,"you won")
def showlogo():
    print(''' _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/    ''')
    
