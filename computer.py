import random
import battleship_board as b
import battleship as p
class Computer():
    """
    Class Contributed to by Arjun A
    """
    def __init__(self, mode, size=10):
        """
        Contributed to by Arjun A
        """
        self.score = 0
        self.mode = mode
        self.size = size
        self.board = b.Board(size)
        self.mediumToggle = True
        self.directionToggle = 0
        self.hardToggle = 0
        
        types = ['b', 'd', 'a', 's', 'c']
        letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        lengths = [4, 2, 5, 3, 3]
        directions = ['H', 'V']
        while True:
            if len(types) == 0:
                break
            if (self.board.place_ship(b.Position(random.randint(1, self.board.getBoardSize()), letters[random.randint(0, self.board.getBoardSize()-1)]), lengths[-1], types[-1], directions[random.randint(0, 1)])):
                lengths.pop()
                types.pop()
                continue
            else:
                continue
        print(self.getBoard())
        
        
        
    def shoot(self, otherPlayer):
        """
        Contributed to by Arjun A
        Algorithm: Yes
        Claimed Technique: 8
        """
        other = otherPlayer.board
        check = 0
        if self.mode == 'Easy':
            while True:
                row = random.randint(0, other.getBoardSize()-1)
                col = random.randint(0, other.getBoardSize()-1)
                if other.positions[col][row].isOpen():
                    other.positions[col][row].hit()
                    break
                
        else: # Don't need to check if proper difficulty is inputted, already done.
            check = False
            for row in other.positions:
                if check:
                    break
                availables = [pos for pos in row if pos.getType() == 'x']
                if availables != []:
                    for pos in availables:
                        if self.searchShot(pos, other):
                            check = True
                            break
            if not check:
                while True:
                    row = random.randint(0, other.getBoardSize()-1)
                    col = random.randint(0, other.getBoardSize()-1)
                    if other.positions[col][row].isOpen():
                        other.positions[col][row].hit()
                        break
                        
    def searchShot(self, pos, other):
        """
        Contributed to by Arjun A
        Other is player board
        """
        converts = {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5, 'F': 6, 'G': 7, 
                    'H': 8, 'I': 9, 'J': 10, 'K': 11, 'L': 12, 'M': 13, 'N': 14, 
                    'O': 15, 'P': 16, 'Q': 17, 'R': 18, 'S': 19, 'T': 20, 'U': 21, 
                    'V': 22, 'W': 23, 'X': 24, 'Y': 25, 'Z': 26}
        
        if (other.up(pos)[0] > 0) and (other.up(pos)[1] > 0):
            # print('up found')
            for i in range(1, converts[pos.getY()]):
                if other.positions[converts[pos.getY()]-i-1][pos.getX()-1].isOpen():
                    other.positions[converts[pos.getY()]-i-1][pos.getX()-1].hit()
                    break
        elif (other.right(pos)[0] > 0) and (other.right(pos)[1] > 0):
            # print('right found')
            for i in range(1, other.getBoardSize()-pos.getX()):
                if other.positions[converts[pos.getY()]-1][pos.getX()+i-1].isOpen():
                    other.positions[converts[pos.getY()]-1][pos.getX()+i-1].hit()
                    break
        elif (other.down(pos)[0] > 0) and (other.down(pos)[1] > 0):
            # print('down found')
            for i in range(1, other.getBoardSize()-converts[pos.getY()]):
                if other.positions[converts[pos.getY()]+i-1][pos.getX()-1].isOpen():
                    other.positions[converts[pos.getY()]+i-1][pos.getX()-1].hit()
                    break
        elif (other.left(pos)[0] > 0) and (other.left(pos)[1] > 0):
            # print('left found')
            for i in range(1, pos.getX()):
                if other.positions[converts[pos.getY()]-1][pos.getX()-i-1].isOpen():
                    other.positions[converts[pos.getY()]-1][pos.getX()-i-1].hit()
                    break
        else:
            if (other.up(pos)[1] > 0):
                # print('up found')
                for i in range(1, converts[pos.getY()]):
                    if other.positions[converts[pos.getY()]-i-1][pos.getX()-1].isOpen():
                        print(pos.getX()-1, converts[pos.getY()]-i-1)
                        other.positions[converts[pos.getY()]-i-1][pos.getX()-1].hit()
                        break
            elif (other.right(pos)[1] > 0):
                # print('right found')
                for i in range(1, other.getBoardSize()-pos.getX()):
                    if other.positions[converts[pos.getY()]-1][pos.getX()+i-1].isOpen():
                        print(pos.getX()+i-1, converts[pos.getY()]-1)
                        other.positions[converts[pos.getY()]-1][pos.getX()+i-1].hit()
                        break
            elif (other.down(pos)[1] > 0):
                # print('down found')
                for i in range(1, other.getBoardSize()-converts[pos.getY()]):
                    if other.positions[converts[pos.getY()]+i-1][pos.getX()-1].isOpen():
                        print(pos.getX()-1, converts[pos.getY()]+i-1)
                        other.positions[converts[pos.getY()]+i-1][pos.getX()-1].hit()
                        break
            elif (other.left(pos)[1] > 0):
                # print('left found')
                for i in range(1, pos.getX()):
                    if other.positions[converts[pos.getY()]-1][pos.getX()-i-1].isOpen():
                        print(pos.getX()-i-1, converts[pos.getY()]-1)
                        other.positions[converts[pos.getY()]-1][pos.getX()-i-1].hit()
                        break
            else:
                # print('none found')
                return False
        return True
    
    def shipsLeft(self, other):
        """
        Contributed to by Arjun A
        """
        return other.shipsLeft()
    
    def getBoard(self):
        """
        Contributed to by Arjun A
        """
        
        hidden = b.Board(self.size)
        for i in range(0, hidden.getBoardSize()):
            for j in range(0, hidden.getBoardSize()):
                if self.board.positions[i][j].getType() in ['x', 'o']:
                    hidden.positions[i][j].setType(self.board.positions[i][j].getType())
                
                
        return f'Enemy Board: \n{hidden}\n'
