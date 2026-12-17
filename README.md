# INST326-Final-Project-Battleship
This is our group final project where we are recreating battleship in python

Team Members: Arjun Aute, Emmanuel Nhira, Immama Khan, Brian Chaponan

## Python Version/Dependencies
Python Version: 3.13
Approved Dependencies: random, regex
Other setup - none

## Launch game command
Run the code to launch the game - input computer difficulty as either (‘Easy’, ‘Normal’) to begin.

## Gameplay Walkthrough

All prompts will give you an example or options in parentheses after the prompt. Use those as a guide.
Upon starting, enter a difficulty level as per the prompt: ‘Easy’ or ‘Normal’ (minus the quotes).

Once chosen, place your ships based on the given prompt - you can tell how long each ship is, as well as the name. First, pick the initial position of the ship, then the direction it extends. For example, placing a ship of length 3 in the positions A1, A2, and A3 would mean inputting A1 as the initial position, and ‘h’ (for horizontal) as the direction.

Once all ships are placed, begin the main loop. Pick a position to fire at, much like before, and the boards will display your hits and misses. Hits are marked with an ‘x’, misses with an ‘o’. The game is over once you or your computer opponent manage to hit every ship position on the opposition’s board.

## Core Capabilities
Placing ships - At the start of the game, place each ship. Try placing ships on top of each other or ones that run off the edges, the game will reject it.

Shooting at ships - Enter a square such as A5. The game reports a hit or miss, marks the square ‘x’ or ‘o’, and rejects squares that are off the board or already fired at.

Computer Opponent - After each of your shots, the computer fires at your board. Its hits and misses appear as ‘x’ or ‘o’ on your board. 

Varying difficulty - Choose Easy (random shots) or Normal (follows up on its hits). Pick Normal, wait for the computer to hit one of your ships, and its next shots land next to that hit.

Varying board sizes - Enter any size from 8-10 at the first prompt. The board, the coordinate range, and the computer’s board all change to match. 

Playing multiple rounds: Once a game is over, the player can play again or end the entire game. Each win is a point and points add up. 

## Original Algorithm
Computer.shoot - Located under computer.py. The shoot() function takes one argument besides self, ‘otherPlayer’, which is a Player object. This object is used to find the Board object that the Player object contains. The function takes a list of open positions from that Board object, and based on the difficulty, fires at one of them. On ‘Easy’ difficulty, the shot is fired randomly at one of the available positions using the random module. On ‘Normal’ difficulty, the shot is fired near previous hits (to attempt to sink ships), and randomly if there are no preceding hits or open spaces near preceding hits.
Note that this function uses the helper function Computer.searchShot, which is used to check nearby spots of previous hits.

## Attribution and Testing
For the manual tests, the first manual test doesn’t need any setup but for the second test, one full game round must occur to test the play-again test. 

For the automated tests, we have test_place_ships_and_overlaps which tests for the placements of ships. This includes testing for ship placements, overlapping ships, and ships that are out of bounds. Test_shooting checks that the shooting function shoots correctly and changes the type to the correct type after shooting. My last two tests check for the directional information of a point which includes up, down, right, and left. My happy case is a point in the middle of the board and my edge case is a corner point (A1).

A test case we did for our game is invalid input and recovery. The first prompt that our game asks for is the size of the board, which was tested for prompts outside the given range which is 8-10 and inside the range.  I tested using 7, 11,  “easy”, and 10. For 7, 11, and “ easy”, it would display “Invalid size, please try again”, asking the player to try again. This is the intended output for any incorrect input meaning that the test passed.   Inputting 10 would prompt the user to input a difficulty, advancing through the setup stages. This is the intended output for correct input which means the test passed.

Another test case we tested for is a complete gameplay cycle and ending. After a round has been played, the program adds one point to the winner and asks the player if they want to continue or not. If the player wants to play again they can type y and they can play again. The game resets with a blank template where the player can input the board size, difficulty, and the ships. If they don’t want to continue, they can type n which ends the game. After playing one round and typing y to place again, it prompts me to input a board size which means the play again function works.

Something that could have been tested more is the sizes. We tested for size 8 and size 10 but more sizes could have been tested for. 

## Contributions
Contributions csv file permanent link: 
https://github.com/enhira64/INST326-Final-Project-Battleship/blob/e5798316d26c1ef93a1c0f2756ed3f2695666e3f/contributions.csv 

## Known Limitations
The first known limitation is that there is no implemented way that determines whether an entire ship has been sunk (and if so, lets the player know). As such, you won’t know whether you’ve sunk a ship or not unless you determine so yourself.
Following that, the computer cannot determine whether it has sunk a ship either, and as such, will continue firing near previous hits (assuming Normal mode) regardless of whether any ships of the given length could actually exist there. Since it fires in order of left-right top-down, this results in it being ‘locked’ onto previous hits until all nearby spots are hit at.

## Annotated Bibliography
https://battleship-game.com/ships The site was used to determine the number of ships, the names of the ships, and the lengths of the ships.
All other knowledge was either prior or through INST326 Course Materials.
