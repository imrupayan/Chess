""""
This class is reponsible for storing all the information about the current state of c chess game. 
It will also be reponsible fo rthe valid moves at the current state. 
It will also keep a move log. 
"""
class GameState():
    def __init__(self):
        #board is an 8x8 2d list, each element of the list has 2 character.
        #the first character represents the color of the piece, "b" or "w"
        #The second character represents the type of the piece, "K", "Q", "R", "B", "N" or "p"
        self.board=[
            ["bR", "bN", "bB", "bQ", "bK", "bB", "bN", "bR"],
            ["bp", "bp", "bp", "bp", "bp", "bp", "bp", "bp"],
            ["--", "--", "--", "--", "--","--", "--", "--"],
            ["--", "--", "--", "--", "--","--", "--", "--"],
            ["--", "--", "--", "--", "--","--", "--", "--"],
            ["--", "--", "--", "--", "--","--", "--", "--"],
            ["wp", "wp", "wp", "wp", "wp", "wp", "wp", "wp"],
            ["wR", "wN", "wB", "wQ", "wK", "wB", "wN", "wR"]
        ]
        self.whiteToMove=True
        self.moveLog=[]