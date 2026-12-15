import battleship_board as b
class Player:
    def __init__(self, score=0, size=10):
        """
        Contributed to by Immama K, Arjun A
        """
        
        self.score = score
        self.board = b.Board(size)
    
    def get_score(self):
        """
        Contributed to by Immama K
        """
        return self.score

    def shoot(self, board):
        """
        Contributed to by Immama K, Arjun A
        """
        
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        size = board.getBoardSize()
        last_letter = letters[size - 1]

        while True:
            raw = input(f"Enter your shot (A-{last_letter}, 1-{size}), e.g. B5: ")
            raw = raw.strip().upper().replace(" ", "")
        
            #Format check
            if len(raw) < 2 or not raw[0].isalpha() or not raw[1:].isdigit():
                print("Invalid format. Use a letter then a number, like B5.")
                continue
    
            letter = raw[0]
            number = int(raw[1:])

            #Bounds check
            if letter not in letters[:size] or not (1 <= number <= size):
                print(f"Out of bounds. Letters go A-{last_letter}, numbers 1-{size}.")
                continue

            #Board.position[row][col]: row from the letter, column from the number
            position = board.positions[letters.index(letter)][number - 1]

            #Repeat-shot check: "x" = hit, "o" = miss
            if position.getType() in ("x", "o"):
                print("You already shot there. Pick a different spot.")
                continue
            
            if position.hit():
                print('Successful hit.')
            else:
                print('Miss.')
            
            return position
    
    def getBoard(self):
        """
        Contributed to by Arjun A
        """
        
        return f'Your Board: \n {self.board} \n'
