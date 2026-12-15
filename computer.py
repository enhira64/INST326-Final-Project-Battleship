import random
import battleship_board as b
import battleship as p
class Computer():
    """
    Class Contributed to by Arjun A
    """
    def __init__(self, mode, size=10):
        """
        Contributed to by Arjun A, Immama K
        """
        self.score = 0
        self.mode = mode
        self.board = b.Board(size)
        self.mediumToggle = True
        self.directionToggle = 0
        self.hardToggle = 0
        
        types = ['b', 'd', 'a', 's', 'c']
        letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'[:size]
        lengths = [4, 2, 5, 3, 3]
        directions = ['H', 'V']
        while True:
            if len(types) == 0:
                break
            if (self.board.place_ship(b.Position(random.randint(1, size), letters[random.randint(0, size - 1)]), lengths[-1], types[-1], directions[random.randint(0, 1)])):
                lengths.pop()
                types.pop()
                continue
            else:
                continue
        print(self.getBoard())
        
        
        
    def shoot(self, otherPlayer):
        """
        Contributed to by Arjun A
        """
        other = otherPlayer.board
        check = 0
        if self.mode == 'Easy':
            while True:
                row = random.randint(0, other.size-1)
                col = random.randint(0, other.size-1)
                if other.positions[col][row].isOpen():
                    other.positions[col][row].hit()
                    break
                
        elif self.mode == 'Medium':
            firstPosList = [pos for pos in other.positions if pos.isOpen()]
            mid = len(firstPosList) // 2
            secondPosList = firstPosList[mid:]
            firstPosList = firstPosList[:mid]
            if self.mediumToggle:
                # self.searchShot(self, firstPosList, other)
                self.mediumToggle = not self.mediumToggle
            else:
                # self.searchShot(self, secondPosList, other)
                self.mediumToggle = not self.mediumToggle
                
        elif self.mode == 'Hard':
            # Implement hard mode
            firstPosList = [pos for pos in other.positions if pos.isOpen()]
            
            pass
        else:
            pass
                        
    def searchShot(self, list, other):
        """
        Contributed to by Arjun A
        """
        for pos in list:
            if pos.isOpen():
                if other.up(pos) > 0:
                    pos.hit()
                    break
                elif other.right(pos) > 0:
                    pos.hit()
                    break
                elif other.down(pos) > 0:
                    pos.hit()
                    break
                elif other.left(pos) > 0:
                    pos.hit()
                    break
                else:
                    continue
    
    def searchShotHard(self, list, other):
        """
        For Hard mode only.
        Searches and hits a position based on the following criteria.
        Checks that the position is open, the spaces around it are
        hits or empty, and the amount in a line are equal to or greater than
        the smallest remaining ships length.
        If any positions are already hit, prioritizes them. The more hits in a line,
        the higher priority.
        Once prioritized lists of possible positions is made, splits them into three
        sections each, and uses self.hardToggle to pick section one to use, before hitting
        the first position in it. 
        
        
        Args: list (list of Position Objects), other (Board object)
        
        Side Effects: Changes the opponent's shot position to a hit/miss.
        
        Contributed to by Arjun A
        """
        # I am half dead while writing this
        ordered = []
        shipsLeft = self.shipsLeft(other)
        for pos in list:
            up = pos.up('hit')
            down = pos.down('hit')
            left = pos.left('hit')
            right = pos.right('hit')
            if ((right > 0) and (right('hit') < shipsLeft[0])):
                if (left > 0):
                    if ((left + right) < shipsLeft[0]):
                        pos.hit()
                        
                    
        
        
        
        
        pass
    
    
    def checkBoard(self):
        """
        Contributed to by Arjun A
        """
        availables = [pos for pos in self.board.positions if pos.isOpen()]
        if availables == []:
            return False
        return True
    
    def shipsLeft(self, other):
        """
        Contributed to by Arjun A
        """
        return other.shipsLeft()
    
    def getBoard(self):
        """
        Contributed to by Arjun A, Immama K
        """
        
        hidden = b.Board(self.board.size)
        for i in range(0, hidden.size):
            for j in range(0, hidden.size):
                if self.board.positions[i][j].getType() == 'x' or self.board.positions[i][j].getType() == 'o':
                    hidden.positions[i][j].setType(self.board.positions[i][j].getType())
                
                
        return f'Enemy Board: \n{hidden}\n'
