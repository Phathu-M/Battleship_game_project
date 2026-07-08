import sys
from PyQt5.QtWidgets import * 
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from GameClient import *


class gcontrol(QThread):  # The class that inherits from QTHread
    signal=pyqtSignal(str)
    def __init__(self):
     QThread.__init__(self)
     

    def run(self):       # function containing the play loop
       GC=GameClient()
       while True:
            msg = GC.receive_message()
            if len(msg): self.signal.emit(msg)
            else: break   

    
class BattleShip(QWidget,GameClient):  #inherit QWidget
    '''define labels ,pushbutton,textedit area and qline edit and other properties of self widget'''
    def __init__(self,parent=None):
        QWidget.__init__(self, parent)   #call the instructor
        GameClient.__init__(self)
        self.role = None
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
        self.play=QPushButton('How To Play')
        self.exit=QPushButton('Exit')
        self.mlabel_box=QGroupBox('Feedback Messages')
        self.textedit=QTextEdit()
        self.textedit.setReadOnly(True)
        self.textedit.resize(250,250)
        self.movep=QLabel("Move:")
        self.entermove=QLineEdit()
        self.play1=QPushButton('Play')
        
        
        self.role_box=QGroupBox('Role')
        self.role=QLabel('Role')
        
        self.score_box=QGroupBox('Scoreboard')
        
        self.C_score=QLabel('Captain: 0')
        self.G_score=QLabel('General: 0')  
        
        self.setPalette(QPalette(QColor(220, 198, 224)))
        self.setAutoFillBackground(True)         
        
        self.ggrid=QGroupBox('Game Board')  
        """create & combine horizontal ,self.grid and vertical layouts to form a complete self widget"""
        self.grid=QGridLayout()    #self.grid layout
        # Create row and column labels
        for i in range(0, 6):
            self.row_label = QLabel(str(i))
            self.row_label.setStyleSheet("border: 1px solid rgb(76, 0, 153);")
            self.col_label = QLabel(str(i))
            self.col_label.setStyleSheet('border: 1px solid rgb(76, 0, 153);')

            self.grid.addWidget(self.row_label, i+1, 0)
            self.grid.addWidget(self.col_label, 0, i+1)

        # Create self.grid using QLabel widgets
        for i in range(0, 6):
            for j in range(0, 6):
                self.glabel = QLabel(f"{i}, {j}")
                self.glabel.setStyleSheet("border: 1px solid black;")
                self.grid.addWidget(self.glabel, i+1, j+1)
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
        hbox1.addWidget(self.movep)
        hbox1.addWidget(self.entermove)
        hbox1.addWidget(self.play1)
        hbox1_widget = QWidget()
        hbox1_widget.setLayout(hbox1)
        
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
        vbox1.addWidget(self.mlabel_box)
        vbox1.addWidget(self.exit)
        vbox1_widget = QWidget()
        vbox1_widget.setLayout(vbox1)

        hboxx=QHBoxLayout()  #horizontal main layout
        hboxx.addWidget(vbox_widget)
        hboxx.addWidget(vbox1_widget)
        hboxx_widget = QWidget()
        hboxx_widget.setLayout(hboxx) 
        self.setLayout(hboxx)
        
        self.loop_thread2= gcontrol()
        self.exit.clicked.connect(self.close)
        self.play.clicked.connect(self.HowToPlay)
        self.connectb.clicked.connect(self.Connect)

        '''self.loop_thread2.signal.connect(self.Handle_msg)
        self.play1.clicked.connect(self.loop_thread2.start)'''
        self.play1.clicked.connect(self.playmove)

    def HowToPlay(self):
        # Create a QMessageBox instance and set its text
        popup = QMessageBox()
        popup.setWindowTitle('How To Play')
        popup.setText('Players must first connect to the server using the IP adress of their devices.\nGame is then played between 2 players.\nEach player is assigned a role, Captain (C) or General (G).\nFive boats are placed on the board.\nEach boat covers two blocks\nEach player gets a turn to choose a position on the board to fire a shot at sinking a boat.\nThe aim is to sink all five boats and have the most hits.\nThe player waits for another player before he/she can play.\nOnly one player can play in each turn.\nOne point is assigned to a player after he/she has chosen a position which hits a boat the first time and two points are assigned to a player if the same boat is hit again and is sunk.\nThe winner is the player to get the most hit points after all five boats are sunk.')
        popup.exec_()  
    
    def playmove(self):
        text = self.entermove.text()
        self.send_message(text)
        msg=self.receive_message()
        print(msg)

    def Handle_msg(self,msg):   # THe handle function
       print(msg)
       msg=msg.split(',')
       if msg[0]=='new game':
          if msg[1]=='C':
            self.role.setText(msg[1])
            self.role.setFont(QFont('Times New Roman',10,2))
          if msg[1]=='G':
            self.role.setText(msg[1])
            self.role.setFont(QFont('Times New Roman',10,2))  
       elif msg[0]=="your move":
           self.textedit.append(msg[0])
           self.textedit.update()
           self.textedit.show()
           move=self.entermove.text()
           GameClient.send_message(move)
       elif msg[0]=="invalid move":
            self.textedit.append("invalid move play again")
            self.textedit.update()
            self.textedit.show()
       elif msg[0]=="opponents move":
          self.textedit.append("opponents move\nwait")
          self.textedit.update() 
       elif msg[0]=="valid move":
           self.textedit.append("valid move entered")
           self.textedit.update()
           self.textedit.show()
           captain_new_score=int(msg[4])  #Allocate new scores after move is made
           general_new_score=int(msg[5])
           self.C_score.setText("Captain: {}".format(msg[4]))
           self.G_score.setText("General: {}".format(msg[5]))
           self.symbol=str(msg[1]).upper
           self.symbol1=str(msg[1]).lower   
           print(self.symbol,self.symbol1)                 
           if captain_new_score==(self.ScoreCaptain+1):      
               self.ScoreCaptain+=1
               label_widget = self.grid.itemAtPosition(int(msg[2])+1,int(msg[3])+1).widget()
               label_widget.setText(self.symbol)
           elif captain_new_score==(self.ScoreCaptain+2):
               self.ScoreCaptain+=2
               label_widget = self.grid.itemAtPosition(int(msg[2])+1,int(msg[3])+1).widget()
               label_widget.setText(self.symbol)   
           elif general_new_score==(self.ScoreGeneral+1):
                self.ScoreGeneral+=1
                label_widget = self.grid.itemAtPosition(int(msg[2])+1,int(msg[3])+1).widget()
                label_widget.setText(self.symbol)
           elif general_new_score==(self.ScoreGeneral+2):
                self.ScoreGeneral+=2
                label_widget = self.grid.itemAtPosition(int(msg[2])+1,int(msg[3])+1).widget()
                label_widget.setText(self.symbol)
           elif captain_new_score==self.ScoreCaptain :
               label_widget = self.grid.itemAtPosition(int(msg[2])+1,int(msg[3])+1).widget()
               label_widget.setText(self.symbol1)
           elif general_new_score==self.ScoreGeneral :
               label_widget = self.grid.itemAtPosition(int(msg[2])+1,int(msg[3])+1).widget()
               label_widget.setText(self.symbol1)
       elif msg[0]== "game over":
            if self.role=='C':
                if msg[1]=='C':
                    self.textedit.append("game over,W")
                    self.textedit.update()
                elif msg[1]=='T':
                   self.textedit.append("game over,T")
                   self.textedit.update()
                elif msg[0]=='G':
                  self.textedit.append("game over,L")
                  self.textedit.update()
            if self.role=='G':
                if msg[1]=='G':
                    self.textedit.append("game over,W")
                    self.textedit.update()
                elif msg[1]=='T':
                   self.textedit.append("game over,T")
                   self.textedit.update()
                elif msg[0]=='G':
                  self.textedit.append("game over,L")
                  self.textedit.update()
       elif msg[0] =="exit":   #tell player that someone exited the game
            self.textedit.append("opponent left the game") 
            self.textedit.update()
    def Connect(self):   # function to connect to server
        while True:
            try:
            
                host=self.server.text()
                self.connect_to_server(host)
                self.textedit.append(">> user connected")
                self.textedit.update()
                
                msg = self.receive_message()
                if len(msg):
                    if msg=="new game,C":
                        self.role.setText("C")
                        self.role.setFont(QFont('Times New Roman',10,2))
                    if msg=="new game,G":
                        self.role.setText('G')
                        self.role.setFont(QFont('Times New Roman',10,2))
                       
                
                msg = self.receive_message()
                if len(msg):
                    if msg=="your move":
                        self.textedit.append("your move")
                        self.textedit.update()
                        self.textedit.show()
                    if msg=="opponents move":
                        self.textedit.append("opponents move\nwait")
                        self.textedit.update() 
                        self.textedit.show()
                        
                break
            except:
                self.textedit.append('Error connecting to server!')
                self.textedit.update()
            self.textedit.show()
            
            """new_label = QLabel(self.symbol, self)
               self.grid.addWidget(new_label, int(msg[2])+1,int(msg[3])+1)
               new_label.setText("New Text")""" 

    
def main():
    app = QApplication(sys.argv)
    thread_widget = BattleShip()		# create MyWidget object
    thread_widget.show()
    sys.exit(app.exec_())

main()