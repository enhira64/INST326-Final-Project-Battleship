import re
import battleship as p
import battleship_board as b
import computer as c

# One entry per game played: True = player won, False = computer won.
scores = []

def main():
    """
    Contributed to by Arjun A, Emmanuel N, Immama K
    Pair Programming, Driven by Arjun, Navigated by Emmanuel
    (Arjun) Claimed Techniques: 11;13
    """

    while True:
        raw = input('Please enter the board size (6-26, e.g. 10): ')
        if raw.isdigit() and 6 <= int(raw) <= 26:
            size = int(raw)
            break
        print('Invalid size, please try again')
    last = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'[size - 1]
    
    user = p.Player(size=size)
    while True:
        diff = input('Please enter Computer difficulty (Easy/Normal): ').lower()
        if diff in ['easy', 'normal']:
            break;
        else:
            print('Invalid difficulty, please try again.')
    
    computer = c.Computer(diff.capitalize(), size)

    # Loop for user placing ships
    types = ['b', 'd', 'a', 's', 'c']
    lengths = [4, 2, 5, 3, 3]
    print('The ships are designated as B, D, A, S, and C. The Battleship has a length of 4,')
    print('the Destroyer has a length of 2, the Aircraft Carrier is 5, Submarine 3, and Cruise 3.')
    print(f'Input positions as (YX). Y is a letter A-{last}, X is a number 1-{size}')
    print('Note that ships extend to the right or downwards only from the initial position.')
    while True:
        if len(types) == 0:
            break
        board = user.board
        base = input(f"Please pick the location of the end of the ship designated as {types[-1]} (length {lengths[-1]}): ")
        coord = re.fullmatch(r'([A-Za-z])(\d{1,2})', base.strip())
        if not coord or coord.group(1).upper() > last or not (1 <= int(coord.group(2)) <= size):
            print('Invalid Coordinate, retry.')
            continue
        print('\nPlease enter the direction the ship goes from the initial coordinate.')
        direction = input('Type H for horizontal, V for vertical: ').upper()
        if board.place_ship(b.Position(int(coord.group(2)), coord.group(1).upper()), lengths[-1], types[-1], direction):
            types.pop()
            lengths.pop()
            print(user.getBoard())
            print('Placed!')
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
        
    return winner

def show_score():
    """
    Print the running score across all games played this session.

    Counts wins (True) and losses (False) in the module-level `scores`
    list and prints them along with the total number of games played,
    e.g. "Score - You: 2 Computer: 1 (games played: 3)".

    Returns:
        None

    Contributed to by Immama K
    """
    
    wins = scores.count(True)
    losses = scores.count(False)
    print(f'Score - You: {wins} Computer: {losses} (games played: {len(scores)})')

def ask_play_again():
    """
    Ask the player whether they want another game.

    Re-prompts until the player enters y/yes or n/no. Input is
    case-insensitive and surrounding whitespace is ignored.

    Returns:
        bool: True if the player wants to play again, False otherwise.

    Contributed to by Immama K
    """
    
    while True:
        answer = input('Would you like to play again? (y/n): ').strip().lower()
        if answer in ('y', 'yes'):
            return True
        if answer in ('n', 'no'):
            return False
        print('Please enter y or n.')


if __name__ == '__main__':
    while True:
        scores.append(main())
        show_score()
        if not ask_play_again():
            break
    print('\nThanks for playing! :)')
