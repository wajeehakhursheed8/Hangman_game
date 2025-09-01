import random as rd  #random func for generating random words 
import manvisuals
import rdwrd 


outword=rd.choice(rdwrd.words_list)
print(outword)
dashrdwrd=[]
for i in range (len(outword)): #here we made an empty list named dashrdwrd and by for loop we just printing the dashes for rdwrd
    dashrdwrd += '_'
    
print(dashrdwrd)
lives=6
endofgame = False
while not endofgame:
    guessed_letter=input('Guess a letter!').lower()
    for value in range(len(outword)):
        if outword[value] == guessed_letter and dashrdwrd[value] == "_":
         dashrdwrd[value] = guessed_letter
         break  # reveal only one occurrence per guess
    
    #for value in range(len(outword)): # 0 1 2 3 4
     #  leter=outword[value]
      # if leter == guessed_letter:
       #   dashrdwrd[value]=guessed_letter


    print(dashrdwrd)  #this will display the correct guessed word in '_'
    if guessed_letter not in outword:
        lives -=1
    if lives == 0:
        endofgame=True
        print('You Loose!!')
    if '_' not in dashrdwrd:
        endofgame=True
        print('You Win!!')
    #print(manvisuals.oji[lives]) #this will display the hangman stages in visual





        
  
     
           
           
       

    