import battleship_board as b

def check_format(raw):
     """
    Check that a shot string looks like a letter followed by a number.

    Only the shape of the string is checked, not whether the coordinate
    fits on the board. Use check_bounds for that.

    Args:
        raw (str): The cleaned shot input, e.g. "B5" or "J10".

    Returns:
        bool: True if raw is at least two characters long, starts with a
        letter, and the rest is all digits. Otherwise False.

    Contributed to by Immama K
    """
    return (len(raw) >= 2 and raw[0].isalpha() and int(raw[1]).isdigit() and int(raw[-1]).isdigit())

def check_bounds(letter, number, size):
    """
    Check that a coordinate falls on a board of the given size.

    Args:
        letter (str): Uppercase row letter, e.g. "B".
        number (int): Column number, starting at 1.
        size (int): Board width/height (6-26).

    Returns:
        bool: True if letter is within the first `size` letters of the
        alphabet and 1 <= number <= size. Otherwise False.

    Contributed to by Immama K
    """
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return letter in letters[:size] and 1 <= number <= size
    
class Player:
    """
    A human player who owns a board and shoots at an opponent's board.

    Attributes:
        score (int): The player's score.
        board (Board): The player's own board.
    """    
    def __init__(self, score=0, size=10):
        """
        Create a player with a score and an empty board.

        Args:
            score (int, optional): Starting score. Defaults to 0.
            size (int, optional): Board width/height. Defaults to 10.

        Contributed to by Immama K, Arjun A.
        (Immama) claimed technique: 2
        """        
        
        self.score = score
        self.board = b.Board(size)
    
    def get_score(self):
        """
        Return the player's current score.

        Returns:
            int: The value stored in self.score.

        Contributed to by Immama K
        """
        return self.score

    def shoot(self, board):
        """
        Prompt the player for a shot and fire it at the given board.

        Keeps asking until the player enters a coordinate that is
        correctly formatted, on the board, and not already shot at.
        Input is uppercased and spaces are removed, so "b 5" works.
        Prints "Successful hit." or "Miss." after the shot lands.

        Args:
            board (Board): The opponent's board to shoot at.

        Returns:
            Position: The position that was shot. Its type is now "x"
            (hit) or "o" (miss).

        Contributed to by Immama K, Arjun A
        (Immama) claimed technique: 3
        """
        
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        size = board.getBoardSize()
        last_letter = letters[size - 1]

        while True:
            raw = input(f"Enter your shot (A-{last_letter}, 1-{size}), e.g. B5: ")
            raw = raw.strip().upper().replace(" ", "")
        
            #Format check
            if not check_format(raw):
                print("Invalid format, Use a letter then a number, like B5.")
                continue
    
            letter = raw[0]
            number = int(raw[1:])

            #Bounds check
            if not check_bounds(letter, number, size):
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
    Return the player's own board as a printable string.

    The board is shown in full, including the player's ship letters, hits
    ("x") and misses ("o"). It is prefixed with a "Your Board:" label.

    Returns:
        str: The label followed by the formatted board.

    Contributed to by Arjun A
    """
        
        return f'Your Board: \n {self.board} \n'
