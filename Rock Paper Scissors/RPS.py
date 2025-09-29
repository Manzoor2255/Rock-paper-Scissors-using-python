import random as rd
list1=['Rock','Paper','Scissor']
list2=list1.copy()
player1=rd.choice(list1)
player2=rd.choice(list2)
print(f"Player1 Chooses {player1}")
print(f"Player2 Chooses {player2}\n")
if player1=='Rock' and player2=='Paper':
    print('Paper beats Rock Player 2 wins')
elif player1=='Rock' and player2=='Scissor':
    print('Rock beats Scissor Player 1 wins')
elif player1=='Scissor' and player2=='Paper':
    print('Scissor beats Paper Player 1 wins')
elif player1=='Scissor' and player2=='Rock':
    print('Rock beats Scissor Player 2 wins')
elif player1=='Paper' and player2=='Scissor':
    print('Scissor beats Paper Player 2 wins')
elif player1=='Paper' and player2=='Rock':
    print('Paper beats Rock Player 1 wins')
else:
    print(f'{player1} and {player2} end in a DRAW')