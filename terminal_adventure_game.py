import random

q1=input('You are in a dark room. Do you want to go left or right? (left/right):')

if q1.lower() == 'left':
    print('You have encountered a monster!')
    q2 = input('Do you want to fight or run? (fight/run): ')
    if q2.lower() == 'fight':
        print('You bravely fight the monster and win!')
        q3 = input('Do you want to search the room or leave? (search/leave): ')
        if q3.lower() == 'search':
            print('You find a treasure chest filled with gold!')
        else:
            print('You leave the room safely.')
    else:
        print('You run away safely, but you missed the treasure.')
elif q1.lower() == 'right':
    print('You find a peaceful garden.')
    q2 = input('Do you want to sit and relax or explore further? (relax/explore): ')
    if q2.lower() == 'relax':
        print('You sit down and enjoy the tranquility of the garden.')
    else:
        print('You find a hidden path leading to a beautiful waterfall!')
else:
    print('Invalid choice. Please start over and choose left or right.')
print('Thank you for playing the adventure game!')
print('Game Over.')
print('Your adventure ends here.')
print('Hope you enjoyed the game!')