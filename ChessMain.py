"""
This is our main driver file.
It will responsible for handling user input and displaying the cureent Gamestate object. 
"""

import pygame as p
import ChessEngine


WIDTH=HEIGHT=512 #400 is another option
DIMENSION=8 #dimensions of a chess board 8x8
SQ_Size= HEIGHT // DIMENSION
MAX_FPS=15 #for animation later on
IMAGES = {}

def loadImages():
    pieces=["wp", "wR", "wN", "wB", "wK", "wQ", "bp", "bR", "bN", "bB", "bK", "bQ"]
    for piece in pieces:
        IMAGES[piece]=p.transform.scale(p.image.load("chess image/" + piece + ".png"), (SQ_Size, SQ_Size))
    #Note: we can accesss an image by saying "IMAGES["wp"]"


"""
The main driver for our code. This will handle user input and updating the graphics 
"""

def main():
    p.init()
    screen = p.display.set_mode((WIDTH, HEIGHT))
    clock = p.time.Clock()
    screen.fill(p.Color("white"))
    gs = ChessEngine.GameState()
    loadImages()  #only do this once before the while loop
    running = True
    while running:
        for e in p.event.get():
            if e.type == p.QUIT:
                running = False
            elif e.type==p.MOUSEBUTTONDOWN:
                location=p.mouse.get_pos() #(x,y) location of mouse
                col=location[0]//SQ_Size
                row=location[1]//SQ_Size
        
        drawGameState(screen, gs)
        clock.tick(MAX_FPS)
        p.display.flip()

"""
Responsible for all the graphics within a current game state.
"""
def drawGameState(screen,gs):
    drawBoard(screen)  #draw squares on the board
    # add in piece highlighting or move suggestion (later)
    drawPieces(screen, gs.board) #draw pieces on top of those squares

"""
Draw the squares on the board. The top  left square is always light.
"""
def drawBoard(screen):
    colors= [p.Color("white"), p.Color("grey")]
    for r in range (DIMENSION):
        for c in range (DIMENSION):
            color=colors[((r+c) % 2)]
            p.draw.rect(screen, color, p.Rect(c*SQ_Size, r*SQ_Size, SQ_Size, SQ_Size))

"""
Draw the pieces on the board using the currnet GameState.board
"""

def drawPieces(screen, board):
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            piece = board[r][c]
            if piece != "--":
                screen.blit(IMAGES[piece], p.Rect(c*SQ_Size, r*SQ_Size, SQ_Size, SQ_Size))




if __name__=="__main__":
    main()
