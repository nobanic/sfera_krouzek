#import random
#import my_module
#random_integer = random.randint(1, 10)
#print (random_integer)
#random_float = random.random() * 10
#print (random_float)
#random_number = random.uniform(1, 10)
#print (random_number)

#guess = input ("Heads or tail? ")
#coin_flip = random.randint(1, 2)
#if coin_flip == 1 and guess == ("Heads"):
#    print ("Win")
#elif coin_flip == 2 and guess == ("Tails"):
#    print ("Tails")
#else:
#    print ("Lose")


#states_of_america = ["Delaware", "Pennsylvania", "Washington"]
#print(states_of_america[2])


#import random
#friends = ["Alice", "Bob", "Charlie", "David", "Adrian"]
#print (random.choice(friends))

import random

scissors ='''
   _       ,/'
  (_).  ,/'
   _  ::
  (_)'  `\.
           `\.

           '''

rock = '''

       ,--.--._
------" _, \___)
        / _/____)
        \//(____)
------\     (__)
       `-----"

       '''

paper = '''

          ___..__
  __..--""" ._ __.'
              "-..__
            '"--..__";
 ___        '--...__"";
    `-..__ '"---..._;"
          """"----' 

          '''
player_choice = int(input("Choose your weapon - 0 for scissors 1 - for rock 2 - for paper  "))
if player_choice == 0:
    print (f"You chose{scissors}")
elif player_choice == 1:
    print (f"You chose {rock}")
elif player_choice == 2:
    print(f"You chose {paper}")

PC_choice=random.randint(0, 2)
if PC_choice == 0:
    print (f"PC choose {scissors}")
elif PC_choice ==1:
    print (f"PC choose {rock}")
elif PC_choice == 2:
    print (f"PC choose {paper}")

if player_choice ==0 and PC_choice == 2:
    print ("You won")

elif player_choice == 1 and PC_choice == 0:
    print ("You won")

elif player_choice == 2 and PC_choice == 1:
    print ("You won")

elif player_choice == PC_choice:
    print ("Draw")
else:
    print("You lost, git gud")

