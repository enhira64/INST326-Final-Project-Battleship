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
  
