#MDXPHA011
import sys
from PyQt5.QtWidgets import * 
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from GameClient import *
from gcontrol import gcontrol

class BattleShip(QWidget,GameClient):  #inherit QWidget
    '''define labels ,pushbutton,textedit area and qline edit and other properties of self widget'''
    def __init__(self,parent=None):
        QWidget.__init__(self, parent)   #call the instructor
        GameClient.__init__(self)
        self.r = None
        self.ScoreCaptain=0     
        self.ScoreGeneral=0
        self.setWindowTitle("Battleship client")
        self.setGeometry(100,100,800,500)
        self.welcome=QLabel("WELCOME TO BATTLESHIP GAME")
        self.welcome.setStyleSheet("border: 3px solid rgb(76, 0, 153);")
        self.welcome.setFont(QFont('Times New Roman',20,2))
        self.label=QLabel("Server:") 
        self.server=QLineEdit()
        self.connectb=QPushButton("Connect") 
        self.my_turn = False 
        self.play=QPushButton('How To Play')
        self.exit=QPushButton('Exit')
        self.playagain=QPushButton("play again")
        self.mlabel_box=QGroupBox('Feedback Messages')
        self.textedit=QTextEdit()
        self.textedit.setReadOnly(True)
        self.textedit.resize(250,250)
        self.role_box=QGroupBox('Role')
        self.role=QLabel('Role')
        self.score_box=QGroupBox('Scoreboard')
        self.C_score=QLabel('Captain: 0')
        self.G_score=QLabel('General: 0')  
        self.setPalette(QPalette(QColor(220, 198, 224)))
        self.setAutoFillBackground(True)         
        self.ggrid=QGroupBox('Game Board')  
        """create & combine horizontal ,self.grid and vertical layouts to form a complete self widget"""
    
        #Combo box for colour
        self.colour_combo = QComboBox()
        self.colour_combo.addItems(['Magenta','lightGray','Cyan',"original"])
        self.colorb = QPushButton(" change bcolor ") 
        self.grid=QGridLayout()    #self.grid layout
        # Create row and column labels

        for i in range(0, 6):
            self.row_label = QLabel(str(i))
            self.row_label.setStyleSheet("border: 1px solid rgb(76, 0, 153);")
            self.col_label = QLabel(str(i))
            self.col_label.setStyleSheet('border: 1px solid rgb(76, 0, 153);')
            self.grid.addWidget(self.row_label, i+1, 0)
            self.grid.addWidget(self.col_label, 0, i+1)
    
        # Create gameboard using QLabel widgets
        self.buttons = []

        for i in range(6):
            row = []
            for j in range(6):
                button = QPushButton()
                button.setFixedSize(40, 40)
                button.setStyleSheet("border: 1px solid black;")
                button.clicked.connect(lambda checked, r=i, c=j: self.board_click(r, c))
                self.grid.addWidget(button, i + 1, j + 1)
                row.append(button)
            self.buttons.append(row)
        self.grid_widget = QWidget()
        self.grid_widget.setLayout(self.grid) 
        
        self.grid1=QVBoxLayout()   #vertical layout
        self.grid1.addWidget(self.grid_widget)
        self.ggrid.setLayout(self.grid1)    
        
        hbox= QHBoxLayout()    #horizontal layout
        hbox.addWidget(self.label)
        hbox.addWidget(self.server)
        hbox.addWidget(self.connectb)
        hbox_widget = QWidget()
        hbox_widget.setLayout(hbox)
        
        hbox1=QHBoxLayout()  #horizontal layout
        hbox1_widget = QWidget()
        hbox1_widget.setLayout(hbox1)

        hbox3=QHBoxLayout()  #horizontal layout
        hbox3.addWidget(self.colorb)
        hbox3.addWidget(self.colour_combo)
        hbox3_widget = QWidget()
        hbox3_widget.setLayout(hbox3)

        """vertical layouts"""
        vbox_role=QVBoxLayout()
        vbox_role.addWidget(self.role)
        self.role_box.setLayout(vbox_role)
        
        vbox_score=QVBoxLayout() 
        vbox_score.addWidget(self.C_score)
        vbox_score.addWidget(self.G_score)
        self.score_box.setLayout(vbox_score) 
        
        vbox_messages=QVBoxLayout()
        vbox_messages.addWidget(self.textedit)
        self.mlabel_box.setLayout(vbox_messages)
        
        hbox2=QHBoxLayout()  #horizontal layout
        hbox2.addWidget(self.role_box)
        hbox2.addWidget(self.score_box)
        hbox2_widget = QWidget()
        hbox2_widget.setLayout(hbox2)

        """vertical layouts"""
        vbox = QVBoxLayout()  
        vbox.addWidget(self.welcome)
        vbox.addWidget(hbox_widget)  
        vbox.addWidget(hbox2_widget)
        vbox.addWidget(hbox1_widget)     
        vbox.addWidget(self.ggrid)
        
        vbox_widget = QWidget()
        vbox_widget.setLayout(vbox)
        vbox1 = QVBoxLayout()
        
        vbox1.addWidget(self.play)
        vbox1.addWidget(hbox3_widget)
        vbox1.addWidget(self.mlabel_box)
        vbox1.addWidget(self.playagain)
        vbox1.addWidget(self.exit)
        vbox1_widget = QWidget()
        vbox1_widget.setLayout(vbox1)

        hboxx=QHBoxLayout()  #horizontal main layout
        hboxx.addWidget(vbox_widget)
        hboxx.addWidget(vbox1_widget)
        hboxx_widget = QWidget()
        hboxx_widget.setLayout(hboxx) 
        self.setLayout(hboxx)
        
        # connect buttons to functions and start thread to listen for messages from server
        self.loop_thread2= gcontrol()
        self.colorb.clicked.connect(self.change_color)
        self.connectb.clicked.connect(self.Connect)
        self.loop_thread2.signal.connect(self.handle_msg)
        #self.play1.clicked.connect(self.playmove)
        self.exit.clicked.connect(self.close)
        self.play.clicked.connect(self.HowToPlay)
        self.playagain.clicked.connect(self.Playagain)

    def HowToPlay(self):
        # Create a QMessageBox instance and set its text
        popup = QMessageBox()
        popup.setWindowTitle('How To Play')
        popup.setText('Players must first connect to the server using the IP adress of their devices.\nGame is then played between 2 players.\nEach player is assigned a role, Captain (C) or General (G).\nFive boats are placed on the board.\nEach boat covers two blocks\nEach player gets a turn to choose a position on the board to fire a shot at sinking a boat.\nThe aim is to sink all five boats and have the most hits.\nThe player waits for another player before he/she can play.\nOnly one player can play in each turn.\nOne point is assigned to a player after he/she has chosen a position which hits a boat the first time and two points are assigned to a player if the same boat is hit again and is sunk.\nThe winner is the player to get the most hit points after all five boats are sunk.')
        popup.exec_()  

    def Connect(self):    #connect to server and starting a thread
        while True:
            try:
                host=self.server.text()
                self.loop_thread2.Connecthost(host)
                self.textedit.append(">> user connected")
                self.loop_thread2.start()
                self.connectb.setEnabled(False)
                break
            except:
                #create amessagebox to alert the user that the was an error when connecting to server so try again
                msgbox = QMessageBox() 
                msgbox.setIcon(QMessageBox.Critical)
                msgbox.setWindowTitle("ERROR") 
                msgbox.setInformativeText('Error connecting to server so try again!')
                msgbox.exec_()  
                self.server.clear()              
                return       
            
    # function to handle clicks on the game board buttons
    def board_click(self, row, col):
        if not self.my_turn:
            return
        self.my_turn = False
        move = f"{row},{col}"
        self.loop_thread2.moveentered(move)

    def handle_msg(self,msg):     #Handle msg from server
        self.playagain.setEnabled(False)
        msg1=msg.split(',')
        if msg=="new game,C":
            self.textedit.append("new game")
            self.r='C'
            self.role.setText("C")
            self.role.setFont(QFont('Times New Roman', 24, QFont.Bold))
        if msg=="new game,G":
            self.textedit.append("new game")
            self.r='G'
            self.role.setText('G')
            self.role.setFont(QFont('Times New Roman', 24, QFont.Bold))
        if msg=="your move":
            self.textedit.append("your move")
            self.my_turn = True
            self.textedit.update()
            self.textedit.show()
        if msg=="opponents move":
            self.textedit.append("opponents move\nwait")
            self.my_turn = False
            self.textedit.update() 
            self.textedit.show()
        if msg1[0]=="valid move":     # handle valid moves from player
           self.textedit.append("valid move entered")
           self.textedit.append("move: ({},{})".format(int(msg1[2]),int(msg1[3])))
           self.symbol=str(msg1[1])
           self.symbol1=str(self.symbol.lower())
           self.C_score.setText("Captain: {}".format(msg1[4]))
           self.G_score.setText("General: {}".format(msg1[5]))
           captain_new_score=int(msg1[4])  #Allocate new scores after move is made
           general_new_score=int(msg1[5])  
           self.row=int(msg1[2])+1
           self.col=int(msg1[3])+1  
           btn=self.buttons[self.row-1][self.col-1]
           btn.setFont(QFont('Times New Roman', 14, QFont.Bold))
               
           if captain_new_score==(self.ScoreCaptain+1):      
               self.ScoreCaptain+=1
               btn.setText(self.symbol.upper())
               btn.setStyleSheet("background-color: red; color: white; border: 1px solid black;")
           elif captain_new_score==(self.ScoreCaptain+2):
                 self.ScoreCaptain+=2
                 btn.setText(self.symbol.upper())
                 btn.setStyleSheet("background-color: red; color: white; border: 1px solid black;")
           elif general_new_score==(self.ScoreGeneral+1):
                self.ScoreGeneral+=1
                btn.setText(self.symbol.upper())
                btn.setStyleSheet("background-color: blue; color: white; border: 1px solid black;")
           elif general_new_score==(self.ScoreGeneral+2):
                self.ScoreGeneral+=2
                btn.setText(self.symbol.upper())
                btn.setStyleSheet("background-color: blue; color: white; border: 1px solid black;")
           elif captain_new_score==self.ScoreCaptain :
                btn.setText(self.symbol1)  
                btn.setStyleSheet("background-color: lightgray; color: black; border: 1px solid black;")
           elif general_new_score==self.ScoreGeneral :
                btn.setText(self.symbol1) 
                btn.setStyleSheet("background-color: lightgray; color: black; border: 1px solid black;")
           btn.setEnabled(False)
        if msg1[0]=="invalid move":
            self.textedit.append("invalid move play again")
            self.textedit.update()
            self.textedit.show()
        if msg1[0]== "game over":
            if self.r=='C':
                if msg1[1]=='C':
                    self.textedit.append("game over,W")
                elif msg1[1]=='T':
                   self.textedit.append("game over,T")
                elif msg1[1]=='G':
                  self.textedit.append("game over,L")
            if self.r=='G':
                if msg1[1]=='G':
                    self.textedit.append("game over,W")
                elif msg1[1]=='T':
                   self.textedit.append("game over,T")
                elif msg1[1]=='C':
                  self.textedit.append("game over,L")
            self.playagain.setEnabled(True)
        if msg=="exit":
            self.textedit.append("opponent exited the game")
        if msg=="play again":
            self.playagain.setEnabled(True) 
            self.textedit.append("play again(y/n):")
            self.textedit.append("enter y/n where u enter move then press the play again button")
            

    def change_color(self):     #changing background color        
            
        self.colouring = self.colour_combo.currentText()
        if self.colouring == "original":
            self.setPalette(QPalette(QColor(220, 198, 224)))
        else:
             self.setPalette(QPalette(QColor(self.colouring)))        
            
    def Playagain(self):     #function to restart the game if 2 players  are still connected
        reply = QMessageBox.question(self,"Play Again","Play again?",QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.loop_thread2.moveentered("y")
            self.start_new_game()
        else:
            self.loop_thread2.moveentered("n")
        self.C_score.setText("Captain: {}".format(0))
        self.G_score.setText("General: {}".format(0))
        self.my_turn = False
        self.textedit.clear()
        self.playagain.setEnabled(False)
        
    def start_new_game(self):   #function to reset the game board for a new game
        for i in range(6):
            for j in range(6):
                self.buttons[i][j].setText("")
                self.buttons[i][j].setEnabled(True)
                self.buttons[i][j].setStyleSheet("border: 1px solid black;")
        self.ScoreCaptain=0     
        self.ScoreGeneral=0
  
      
        

def main():
    app = QApplication(sys.argv)
    thread_widget = BattleShip()		# create MyWidget object
    thread_widget.show()
    sys.exit(app.exec_())

main()