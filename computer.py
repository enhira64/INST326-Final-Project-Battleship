# Assuming imports of board and main
# All code below made by Arjun Aute. Specific techniques used will be listed before final upload.
class Computer():
    def __init__(self, mode):
        self.score = 0
        self.mode = mode
        self.board = Board()
        self.mediumToggle = True
        self.directionToggle = 0
        self.hardToggle = 0
        
    def shoot(self, otherPlayer):
        other = otherPlayer.board
        if self.mode == 'Easy':
            for pos in other.board.positions:
                if pos.open():
                    pos.hit()
                    break
                
        elif self.mode == 'Medium':
            firstPosList = [pos for pos in other.positions if pos.open()]
            mid = len(firstPosList) // 2
            secondPosList = firstPosList[mid:]
            firstPosList = firstPosList[:mid]
            if self.mediumToggle:
                self.searchShot(self, firstPosList, other)
                self.mediumToggle = not self.mediumToggle
            else:
                self.searchShot(self, secondPosList, other)
                self.mediumToggle = not self.mediumToggle
                
        elif self.mode == 'Hard':
            # Implement hard mode
            firstPosList = [pos for pos in other.positions if pos.open()]
            
            pass
        else:
            pass
                        
    def searchShot(self, list, other):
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
        Searches and hits a position based on the following critera.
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
        """
        # I am half dead while writing this
        # Finish this
        
        
        
        
        pass
    
    
    def checkBoard(self):
        availables = [pos for pos in self.board.positions if pos.isOpen()]
        if availables == []:
            return False
        return True
    
