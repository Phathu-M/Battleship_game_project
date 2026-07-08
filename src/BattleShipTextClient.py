#Members:MDXPHA011    $ KGTDID002

from GameClient import *

class BattleShipTextClient(GameClient):

    def __init__(self):
        GameClient.__init__(self)
        self.board = [x[:] for x in [[' ']*6]*6] # creates 6x6 game board
        self.role = None # role C (for captain) or G (for general)
        #Initial scores
        self.ScoreCaptain=0     
        self.ScoreGeneral=0
        
    def clear_board(self):
        self.board = [x[:] for x in [[' ']*6]*6]
        
    def input_server(self):
        return input('enter server:')
     
    def input_move(self):
        return input('enter move(0-5,0-5):')
     
    def input_play_again(self):
        return input('play again(y/n):')

    # display the game board in a self.self.self.grid format
    def display_board(self):       
        for row in self.board:
            print(row)
            
# handle messages
    def handle_message(self,msg):
        msg=msg.split(',')   #turn msg from  into a list
        if msg[0] =="exit":   #tell player that someone exited the game
            print("... left the game ")
        if msg[0]=='new game':   # display intial game board and indicate players role
            print("Welcome\nNew Game")
            if msg[1]=='C':
                self.role=msg[1]
                print("Role: Captain")
                self.display_board()

            if msg[1]=="G":
                self.role=msg[1]
                print("Role: General") 
                self.display_board()

        if msg[0]=="your move":  #allocate players turn and allow to enter move if its that players turn
            print("your move") 
            move= self.input_move()
            self.send_message(move)  # send move to server
            
        if msg[0] == "invalid move":  #indicate that move entered by player was invalid so they should replay move
            print("invalid move play again")
           
            
        if msg[0]=="valid move":
           captain_new_score=int(msg[4])  #Allocate new scores after move is made
           general_new_score=int(msg[5])
           print('move:',msg[2],',',msg[3]) #show players move made
           # conditions used to update the board after move showing whether a move is a hit or not
           if captain_new_score==(self.ScoreCaptain+1):      
               self.ScoreCaptain+=1
               self.board[int(msg[2])][int(msg[3])]=str(msg[1]).upper()
           elif captain_new_score==(self.ScoreCaptain+2):
               self.ScoreCaptain+=2
               self.board[int(msg[2])][int(msg[3])]=str(msg[1]).upper()   
           elif general_new_score==(self.ScoreGeneral+1):
                self.ScoreGeneral+=1
                self.board[int(msg[2])][int(msg[3])]=str(msg[1]).upper()
           elif general_new_score==(self.ScoreGeneral+2):
                self.ScoreGeneral+=2
                self.board[int(msg[2])][int(msg[3])]=str(msg[1]).upper()
           elif captain_new_score==self.ScoreCaptain :
                self.board[int(msg[2])][int(msg[3])]=str(msg[1]).lower()
           elif general_new_score==self.ScoreGeneral :
                self.board[int(msg[2])][int(msg[3])]=str(msg[1]).lower()
            #displaying of the updated board and showing each player his/her current score    
           if self.role=='C' :  
               print("score C:",msg[4])
               self.display_board()

           if  self.role=='G':
               print("score G:",msg[5])
               self.display_board()
           
          # tell the player that its the opponents turn to play so wait  until its their turn     
        if msg[0]=="opponents move":    
            print("opponents move\nwait") 
        # tell player the the game is now over and if they lost or won or it was a tie
        if msg[0]== "game over":
            if self.role=='C':
                if msg[1]=='C':
                    print("game over,W")
                elif msg[1]=='T':
                   print("game over,T")
                elif msg[0]=='G':
                  print("game over,L")
            
            if  self.role=='G':
                if msg[1]=='G':
                    print("game over,W")
                elif msg[1]=='T':
                   print("game over,T")
                elif msg[1]=='C':
                  print("game over,L")
        #Ask play if the want to play again after a game is over
        if msg[0]=="play again":
            self.clear_board()
            play=self.input_play_again()
            self.send_message(play)    #send a message to server which is an answer of whether they want to play or not
            
        
    def play_loop(self):
        while True:
            msg = self.receive_message()
            if len(msg): self.handle_message(msg)
            else: break
            
def main():
    bstc = BattleShipTextClient()
    while True:
        try:
            bstc.connect_to_server(bstc.input_server())
            break
        except:
            print('Error connecting to server!')
    bstc.play_loop()
    input('Press enter to exit.')
        
main()