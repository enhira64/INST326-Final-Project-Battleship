class Position:
  """Represents one position on the battleship Board"""
  
  def __init__(self, pos_X, pos_Y, type="."):
        self.pos_X = pos_X  
        self.pos_Y = pos_Y
        self.ship_types = ["b", "d","a", "s","c"]
        self.valid_types = ["x", "o", "."] + self.ship_types
        self.type = type
        
  def getX(self):
      return self.pos_X
    
  def getY(self):
      return self.pos_Y
    
  def getType(self): 
      return self.type
      
  def setType(self, type):
      if type not in self.valid_types:
        raise ValueError("Invalid position") 
      self.type = type
      
  def isOpen(self):
      if self.type == "x" or self.type == "o":
        return False
      else:
        return True
  
  def hit(self):
      if not self.isOpen():
        return None
      if self.type in self.ship_types:
          self.type = "x"
          return True 
      else:
        self.type = "o"
        return False
        
    

class Board:
  """ the battleship board game"""

  
  def __init__(self, size=10): """makes board and its positions"""
    self.size = size
    self.positions = []
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


  for row in range(size):
    board_row = []

    for col in range(size):
      board_row.append(Position(col + 1, letters[row]))

    self.positions.append(board_row)

  """contributor: Brian C
  technique: 11 composition """




  def getBoardSize(self): """returns board size"""
    return self.size
   """contributor: Brian C """

    

  def place_ship(self, position, length, ship_type, direction): """puts ship on board and checks the placement"""
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


    if position.getY() not in letters:
      return False

    row = letters.index(position.getY())
    col = position.getX() -1



    if row < 0 or col >= self.size:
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
        self.poisitions[row][col + i].setType(ship_type)


    elif direction == "V":
      if row + length > self.size:
        return False


      for i in range(length):
        if self.positions[row + i][col].getType() != ".";
          return False

      for i in range(length):
        self.positions[row + i][col].setType(ship_type)


    else:
      return False


    return True





  def __str__(self):
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    board = " "


    for col in range(self.size)
      board += str(col + 1) + " "


    board += "\n"


    for row in range(self.size):
      board += letters[row] + " "


      for col in range(self.size);
        board += self.positions[row][col].getType() + " "

      board += "\n"


    return board
     """contributor: Brian C
  technique: 14 composition """



  def show_board(self): """shows the current board"""
    print(self)


  def up(self, position): """number of open spaces below a position"""
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    
    row = letters.index(positions.getY())
    col = positions.getX() - 1

    count = 0


    for i in range(row - 1, -1, -1):
      if self.positions[i][col].getType() == ".":
        count += 1
      else:
        break


    return count



    def left(self, position): """number of spaces on on the left"""
      letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

      row = letters.index(positions.getY())
      col = positions.getX() - 1

      count = 0


      for i in range(col - 1, -1, -1):
        if self.positions[row][i].getType() == ",":
          count += 1
        else:
          break


      return count




    def right(self, positions):
      letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

      row = letters.index(positionss.getY())
      col = positions.getX() - 1

      count = 0

      for i in range(col + 1, self.size):
        if self.positions[row][i].getType() == ".":
          count += 1
        else:
          break


      return count
    




