class Position:
  """Represents one position on the battleship Board
    Contributed to by Emmanuel N
  
  """
  
  def __init__(self, pos_X, pos_Y, type="."):
    """
    Contributed to by Emmanuel N
    Initializes the Position object.
    """
        self.pos_X = pos_X  
        self.pos_Y = pos_Y
        self.ship_types = ["b", "d","a", "s","c"]
        self.valid_types = ["x", "o", "."] + self.ship_types
        self.type = type
        
  def getX(self):
    """
    Contributed to by Emmanuel N
    """
      return self.pos_X
    
  def getY(self):
    """
    Contributed to by Emmanuel N
    """
      return self.pos_Y
    
  def getType(self): 
    """
    Contributed to by Emmanuel N
    """
      return self.type
      
  def setType(self, type):
    """
    Contributed to by Emmanuel N
    """
      if type not in self.valid_types:
        raise ValueError("Invalid position") 
      self.type = type
      
  def isOpen(self):
    """
    Contributed to by Emmanuel N
    Claimed Technique: 1
    """
      return False if self.type in ("x", "o") else True
  
  def hit(self):
    """
    Contributed to by Emmanuel N
    """
      if not self.isOpen():
        return None
      if self.type in self.ship_types:
          self.type = "x"
          return True 
      else:
        self.type = "o"
        return False

            
class Board:

  
    def __init__(self, size=10):
        """makes the board and its positions

        Contributor: Brian C
        Technique: 11"""
        
      
        self.size = size
        self.positions = []
        
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        for row in range(size):
            board_row = []

            for col in range(size):
                board_row.append(Position(col + 1, letters[row]))

            self.positions.append(board_row)

    def getBoardSize(self):
        """returns board size

        Contributor: Brian C
        """
        
        return self.size

    def place_ship(self, position, length, ship_type, direction):
        """puts ship on the board and checks the placement

        Contributor: Brian C
        """
        
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        # Check len() below
        if position.getY() not in letters or len(position.getY()) != 1:
            return False

        row = letters.index(position.getY())
        col = position.getX() - 1

        if row < 0 or row >= self.size:
            return False

        if col < 0 or col >= self.size:
            return False

        if length <= 0:
            return False

        if ship_type not in ["b", "d", "a", "s", "c"]:
            return False

        if direction == "H":
            if col + length > self.size:
                return False

            for i in range(length):
                if self.positions[row][col + i].getType() != ".":
                    return False

            for i in range(length):
                self.positions[row][col + i].setType(ship_type)

        elif direction == "V":
            if row + length > self.size:
                return False

            for i in range(length):
                if self.positions[row + i][col].getType() != ".":
                    return False

            for i in range(length):
                self.positions[row + i][col].setType(ship_type)

        else:
            return False

        return True

    def __str__(self):
        """returns the board

        Contributor: Brian C
        Technique: 14
        """
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        board = "  "

        for col in range(self.size):
            board += str(col + 1) + " "

        board += "\n"

        for row in range(self.size):
            board += letters[row] + " "

            for col in range(self.size):
                board += self.positions[row][col].getType() + " "

            board += "\n"

        return board

    def show_board(self):
        """shows the current board

        Contributor: Brian C
        """
        print(self)

    def up(self, position):
        """returns number of hits and open spaces above a position

        Contributor: Brian C
        """
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        row = letters.index(position.getY())
        col = position.getX() - 1

        hits = 0
        open_spaces = 0

        for i in range(row - 1, -1, -1):
            if self.positions[i][col].getType() == "x":
                hits += 1
            elif self.positions[i][col].isOpen():
                open_spaces += 1
            else:
                break

        return [hits, open_spaces]

    def down(self, position):
        """returns number of hits and open spaces below a position

        Contributor: Brian C
        """
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        row = letters.index(position.getY())
        col = position.getX() - 1

        hits = 0
        open_spaces = 0

        for i in range(row + 1, self.size):
            if self.positions[i][col].getType() == "x":
                hits += 1
            elif self.positions[i][col].isOpen():
                open_spaces += 1
            else:
                break

        return [hits, open_spaces]

    def left(self, position):
        """returns number of hits and open spaces to the left

        Contributor: Brian C
        """
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        row = letters.index(position.getY())
        col = position.getX() - 1

        hits = 0
        open_spaces = 0

        for i in range(col - 1, -1, -1):
            if self.positions[row][i].getType() == "x":
                hits += 1
            elif self.positions[row][i].isOpen():
                open_spaces += 1
            else:
                break

        return [hits, open_spaces]

    def right(self, position):
        """returns number of hits and open spaces to the right

        Contributor: Brian C
        """
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        row = letters.index(position.getY())
        col = position.getX() - 1

        hits = 0
        open_spaces = 0

        for i in range(col + 1, self.size):
            if self.positions[row][i].getType() == "x":
                hits += 1
            elif self.positions[row][i].isOpen():
                open_spaces += 1
            else:
                break

        return [hits, open_spaces]
    
    def checkFinish(self):
        """
        Contributed to by Arjun A
        """
        
        for i in range(0, self.size):
            for j in range(0, self.size):
                if self.positions[i][j].getType() in ('o', 'x', '.'):
                    continue
                else:
                    return False
        return True
