import pytest
import re
import battleship as p
import battleship_board as b
import computer as c
import main as m 

def test_place_ships_and_overlaps():
    """Test one for testing placement of ships
       It tests for correct placement, overlaps of other ships, and ships placed out of bounds
       Contributed to by Emmanuel N
    """
    board = b.Board(10)
    ship1 = board.place_ship(b.Position(2, "B"), 4,"b", "H")  #places Battleship correctly
    ship2 = board.place_ship(b.Position(3, "B"), 3,"d", "H")  #overlaps with ship 1 (Destroyer)
    ship3 = board.place_ship(b.Position(9, "B"), 5, "a", "H") #out of bounds ship
    
    assert ship1 == True 
    assert ship2 == False
    assert ship3 == False
    
    

def test_shooting():
    """tests that the shooting function shoots correct and changes the type to the correct type after shooting
        Contributed to by Emmanuel N
    """
    board = b.Board(10)
    placed = board.place_ship(b.Position(2, "B"),4,"b", "H")
    
    hit = board.positions[1][1].hit()
    repeat = board.positions[1][1].hit()
    miss = board.positions[5][5].hit()
    
    assert hit == True and board.positions[1][1].getType() == "x"
    assert repeat == None
    assert miss == False and board.positions[5][5].getType() == "o"
    
    
def test_up_down_left_and_right():
    """Happy case for up, down, left, and right to make sure it tracks the corrects amounts of hits and open spaces from
    selected point
     Contributed to by Emmanuel N"""
    board = b.Board(10)
    #sets up a Destroyer which is 2 spaces that has been hit 
    board.positions[5][2].setType("x")
    board.positions[5][3].setType("x")
    checking_point = b.Position(5, "F")
    
    assert board.left(checking_point) == [2, 2]
    assert board.right(checking_point) == [0, 5]
    assert board.up(checking_point)  == [0, 5]
    assert board.down(checking_point)  == [0, 4]
    
def test_up_down_left_and_right_edge():
    """Edge case for up, down, left, and right to make sure it tracks the corrects amounts of hits and open spaces from
        selected point which is a corner space
        Contributed to by Emmanuel N"""
    board = b.Board(10)
    #sets up a Destroyer which is 2 spaces that has been hit
    board.positions[0][0].setType("x")  #A1
    board.positions[0][1].setType("x")  #A2 
    checking_point = b.Position(1, "A")  #checks from #A1 
                  
    assert board.left(checking_point) == [0, 0]
    assert board.right(checking_point) == [1, 8]
    assert board.up(checking_point)  == [0, 0]
    assert board.down(checking_point)  == [0, 9]

     
    


    
    

