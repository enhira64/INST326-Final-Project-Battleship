import re
import battleship.py as p
import battleship_board.py as b
import computer.py as c
def main():
    """
    Contributed to by Arjun A, Emmanuel N
    Pair Programming, Driven by Arjun, Navigated by Emmanuel
    """
    
    user = p.Player()
    while True:
        diff = input('Please enter Computer difficulty (Easy/Medium/Hard): ')
        if diff == 'Easy':
            break;
        else:
            print('Invalid difficult, please try again.')

    computer = c.Computer('Easy')

    # Loop for user placing ships
    types = ['b', 'd', 'a', 's', 'c']
    lengths = [4, 2, 5, 3, 3]
    print('The ships are designated as B, D, A, S, and C. The Battleship has a length of 4,')
    print('the Destroyer has a length of 2, the Aircraft Carrier is 5, Submarine 3, and Cruise 3.')
    print('Input positions as (YX). Y is a letter A-J, X is a number 1-10')
    print('Note that ships extend to the right or downwards only from the initial position.')
    while True:
        if len(types) == 0:
            break
        board = user.board
        base = input(f"Please pick the location of the end of the ship designated as {types[-1]} (length {lengths[-1]}): ")
        coord = re.fullmatch(r'[A-Ja-j](?:10|[1-9])', base)
        if not coord:
            print('Invalid Coordinate, retry.')
            continue
        print('\nPlease enter the direction the ship goes from the initial coordinate.')
        direction = input('Type H for horizontal, V for vertical: ').upper()
        if board.place_ship(p.Position(int(coord.group()[1].upper()), coord.group()[0]), lengths[-1], types[-1], direction):
            types.pop()
            lengths.pop()
            print('\nPlaced!')
            print(user.getBoard())
            print('\n')
        else:
            print('Invalid direction, retry.')
            
    # All player ships placed. Computer ships auto placed.
    print(user.getBoard())
    print(computer.getBoard())
    # Winning player toggle:
    winner = True
    # Main shoot loop
    while True:
        print('Pick a location to shoot on the opposing board.')
        user.shoot(computer.board)
        if (computer.board.checkFinish()):
            break
        print(f'\n{user.getBoard()}')
        print(f'\n{computer.getBoard()}')
        computer.shoot(user)
        if (user.board.checkFinish()):
            winner = False
            break
        print(f'\n{user.getBoard()}')
        print(f'\n{computer.getBoard()}')
        
    print(user.getBoard())
    print(computer.getBoard())
    
    if (winner):
        print('\nCongratulations! You won!\n')
        
    else:
        print('\nYou lost!\n')


main()
