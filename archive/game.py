
import sys
from PyQt5.QtWidgets import * 
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from GameClient import *


class gcontrol(QThread,GameClient):  # The class that inherits from QTHread
    signal=pyqtSignal(str)
    def __init__(self):
     QThread.__init__(self)
     GameClient.__init__(self)

    def run(self):       # function containing the play loop
       while True:
            msg = self.receive_message()
            print(msg)
            if len(msg): self.signal.emit(str(msg))
            else: break
         

    
class BattleShip(QWidget,GameClient):  #inherit QWidget
    '''define labels ,pushbutton,textedit area and qline edit and other properties of self widget'''
    def __init__(self,parent=None):
        QWidget.__init__(self, parent)   #call the instructor
        GameClient.__init__(self)
        self.roles = None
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
        self.g00= QLabel()
        self.g00.setStyleSheet("border: 1px solid black;")
        self.g01= QLabel()
        self.g01.setStyleSheet("border: 1px solid black;")
        self.g02= QLabel()
        self.g02.setStyleSheet("border: 1px solid black;")
        self.g03= QLabel()
        self.g03.setStyleSheet("border: 1px solid black;")
        self.g04= QLabel()
        self.g04.setStyleSheet("border: 1px solid black;")
        self.g05= QLabel()
        self.g05.setStyleSheet("border: 1px solid black;")
        self.g10= QLabel()
        self.g10.setStyleSheet("border: 1px solid black;")
        self.g11= QLabel()
        self.g11.setStyleSheet("border: 1px solid black;")
        self.g12= QLabel()
        self.g12.setStyleSheet("border: 1px solid black;")
        self.g13= QLabel()
        self.g13.setStyleSheet("border: 1px solid black;")
        
        self.g14= QLabel()
        self.g14.setStyleSheet("border: 1px solid black;")
        self.g15= QLabel()
        self.g15.setStyleSheet("border: 1px solid black;")
        self.g20= QLabel()
        self.g20.setStyleSheet("border: 1px solid black;")
        self.g21= QLabel()
        self.g21.setStyleSheet("border: 1px solid black;")
        self.g22= QLabel()
        self.g22.setStyleSheet("border: 1px solid black;")
        self.g23= QLabel()
        self.g23.setStyleSheet("border: 1px solid black;")
        self.g24= QLabel()
        self.g24.setStyleSheet("border: 1px solid black;")
        self.g25= QLabel()
        self.g25.setStyleSheet("border: 1px solid black;")
        self.g30= QLabel()
        self.g30.setStyleSheet("border: 1px solid black;")
        self.g31= QLabel()
        self.g31.setStyleSheet("border: 1px solid black;")
         
        self.g32= QLabel()
        self.g32.setStyleSheet("border: 1px solid black;")
        self.g33= QLabel()
        self.g33.setStyleSheet("border: 1px solid black;")
        self.g34= QLabel()
        self.g34.setStyleSheet("border: 1px solid black;")
        self.g35= QLabel()
        self.g35.setStyleSheet("border: 1px solid black;")
        self.g40= QLabel()
        self.g40.setStyleSheet("border: 1px solid black;")
        self.g41= QLabel()
        self.g41.setStyleSheet("border: 1px solid black;")
        self.g42= QLabel()
        self.g42.setStyleSheet("border: 1px solid black;")
        self.g43= QLabel()
        self.g43.setStyleSheet("border: 1px solid black;")
        self.g44= QLabel()
        self.g44.setStyleSheet("border: 1px solid black;")
        self.g45= QLabel()
        self.g45.setStyleSheet("border: 1px solid black;")
        
        self.g50= QLabel()
        self.g50.setStyleSheet("border: 1px solid black;")
        self.g51= QLabel()
        self.g51.setStyleSheet("border: 1px solid black;")
        self.g52= QLabel()
        self.g52.setStyleSheet("border: 1px solid black;")
        self.g53= QLabel()
        self.g53.setStyleSheet("border: 1px solid black;")
        self.g54= QLabel()
        self.g54.setStyleSheet("border: 1px solid black;")
        self.g55= QLabel()
        self.g55.setStyleSheet("border: 1px solid black;")
        
        """create & combine horizontal ,self.grid and vertical layouts to form a complete self widget"""
        self.grid=QGridLayout()    #self.grid layout
        # Create row and column labels
        self.grid.addWidget(self.g00,0,0)
        self.grid.addWidget(self.g01,0,1)
        self.grid.addWidget(self.g02,0,2)
        self.grid.addWidget(self.g03,0,3)
        self.grid.addWidget(self.g04,0,4)
        self.grid.addWidget(self.g05,0,5)

        self.grid.addWidget(self.g10,1,0)
        self.grid.addWidget(self.g11,1,1)
        self.grid.addWidget(self.g12,1,2)
        self.grid.addWidget(self.g13,1,3)
        self.grid.addWidget(self.g14,1,4)
        self.grid.addWidget(self.g15,1,5)

        self.grid.addWidget(self.g20,2,0)
        self.grid.addWidget(self.g21,2,1)
        self.grid.addWidget(self.g22,2,2)
        self.grid.addWidget(self.g23,2,3)
        self.grid.addWidget(self.g24,2,4)
        self.grid.addWidget(self.g25,2,5)

        self.grid.addWidget(self.g30,3,0)
        self.grid.addWidget(self.g31,3,1)
        self.grid.addWidget(self.g32,3,2)
        self.grid.addWidget(self.g33,3,3)
        self.grid.addWidget(self.g34,3,4)
        self.grid.addWidget(self.g35,3,5)

        self.grid.addWidget(self.g40,4,0)
        self.grid.addWidget(self.g41,4,1)
        self.grid.addWidget(self.g42,4,2)
        self.grid.addWidget(self.g43,4,3)
        self.grid.addWidget(self.g44,4,4)
        self.grid.addWidget(self.g45,4,5)
        
        self.grid.addWidget(self.g50,5,0)
        self.grid.addWidget(self.g51,5,1)
        self.grid.addWidget(self.g52,5,2)
        self.grid.addWidget(self.g53,5,3)
        self.grid.addWidget(self.g54,5,4)
        self.grid.addWidget(self.g55,5,5)
        self.grid_widget = QWidget()
        self.grid_widget.setLayout(self.grid)
        '''  for i in range(0, 6):
            self.row_label = QLabel(str(i))
            self.row_label.setStyleSheet("border: 1px solid rgb(76, 0, 153);")
            self.col_label = QLabel(str(i))
            self.col_label.setStyleSheet('border: 1px solid rgb(76, 0, 153);')

            self.grid.addWidget(self.row_label, i+1, 0)
            self.grid.addWidget(self.col_label, 0, i+1)

        # Create self.grid using QLabel widgets
        for i in range(0, 6):
            for j in range(0, 6):
                self.glabel = QLabel()
                self.glabel.setStyleSheet("border: 1px solid black;")
                self.grid.addWidget(self.glabel, i+1, j+1)
        self.grid_widget = QWidget()
        self.grid_widget.setLayout(self.grid) '''
        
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
        #self.loop_thread2.moveToThread(self.Handle_msg)
        self.connectb.clicked.connect(self.Connect)

        self.loop_thread2.signal.connect(self.Handle_msg)
        self.play1.clicked.connect(self.playmove)

    def HowToPlay(self):
        # Create a QMessageBox instance and set its text
        popup = QMessageBox()
        popup.setWindowTitle('How To Play')
        popup.setText('Players must first connect to the server using the IP adress of their devices.\nGame is then played between 2 players.\nEach player is assigned a role, Captain (C) or General (G).\nFive boats are placed on the board.\nEach boat covers two blocks\nEach player gets a turn to choose a position on the board to fire a shot at sinking a boat.\nThe aim is to sink all five boats and have the most hits.\nThe player waits for another player before he/she can play.\nOnly one player can play in each turn.\nOne point is assigned to a player after he/she has chosen a position which hits a boat the first time and two points are assigned to a player if the same boat is hit again and is sunk.\nThe winner is the player to get the most hit points after all five boats are sunk.')
        popup.exec_()  
    
    def playmove(self):
        print(self.roles)
        text = self.entermove.text()
        self.send_message(text)
        
        msg=self.receive_message()
        print(msg)
        msg1=msg.split(',')
        print(msg1)
        #self.Handle_msg(msg)
        if msg1[0]=="valid move":
           self.entermove.clear()
           print("valid move entered")
           self.textedit.append("valid move entered")
           self.symbol=str(msg1[1])
           self.symbol1=str(self.symbol.lower())
           print(self.symbol,self.symbol1)
           self.C_score.setText("Captain: {}".format(msg1[4]))
           self.G_score.setText("General: {}".format(msg1[5]))
           captain_new_score=int(msg1[4])  #Allocate new scores after move is made
           general_new_score=int(msg1[5])  
           print(captain_new_score,general_new_score)
           self.row=int(msg1[2])+1
           self.col=int(msg1[3])+1      
           print(self.row,self.col)
           if captain_new_score==(self.ScoreCaptain+1):      
               self.ScoreCaptain+=1
               self.grid.addWidget('self.g{}{}'.format(self.row,self.col),self.row,self.col)
               ('self.g{}{}'.format(self.row,self.col)).setText(self.symbol)
           elif captain_new_score==(self.ScoreCaptain+2):
               self.ScoreCaptain+=2
               self.grid.addWidget('self.g{}{}'.format(self.row,self.col),self.row,self.col)
               ('self.g{}{}'.format(self.row,self.col)).setText(self.symbol)
           elif general_new_score==(self.ScoreGeneral+1):
                self.ScoreGeneral+=1
                self.grid.addWidget('self.g{}{}'.format(self.row,self.col),self.row,self.col)
                ('self.g{}{}'.format(self.row,self.col)).setText(self.symbol)
           elif general_new_score==(self.ScoreGeneral+2):
                self.ScoreGeneral+=2
                self.grid.addWidget('self.g{}{}'.format(self.row,self.col),self.row,self.col)
                ('self.g{}{}'.format(self.row,self.col)).setText(self.symbol)
           elif captain_new_score==self.ScoreCaptain :
                self.grid.addWidget('self.g{}{}'.format(self.row,self.col),self.row,self.col)
                ('self.g{}{}'.format(self.row,self.col)).setText(self.symbol)   
           elif general_new_score==self.ScoreGeneral :
                self.grid.addWidget('self.g{}{}'.format(self.row,self.col),self.row,self.col)
                ('self.g{}{}'.format(self.row,self.col)).setText(self.symbol) 
        if msg1[0]=="invalid move":
            self.textedit.append("invalid move play again")
        self.textedit.update()
        self.textedit.show()

        msg=self.receive_message()
        print(msg)
        msg1=msg.split(',')
        print(msg1)
        if msg1[0]=="your move":
           self.textedit.append(msg1[0])
           #self.play1.setEnabled(True)
        if msg1[0]=="opponents move":
          self.textedit.append("opponents move\nwait")
          #self.play1.setEnabled(False)
        self.textedit.update()
        self.textedit.show()
       

    def Handle_msg(self,msg):   # THe handle function
       print(msg)
       msg1=msg.split(',')
       print(msg1)
       if msg1=="new game,C":
            self.role.setText("C")
            self.role.setFont(QFont('Times New Roman',10,2))
       if msg1=="new game,G":
            self.role.setText('G')
            self.role.setFont(QFont('Times New Roman',10,2))
       if msg1[0]=="your move":
           self.textedit.append(msg1[0])
           #self.play1.setEnabled(True)
       if msg1[0]=="opponents move":
          self.textedit.append("opponents move\nwait")
          #self.play1.setEnabled(False)
       if msg1[0]=="invalid move":
            self.textedit.append("invalid move play again")
       if msg1[0]=="valid move":
           #if self.roles=="C" or self.roles="G":
           print("valid move entered")
           self.textedit.append("valid move entered")
           self.symbol=str(msg1[1])
           self.symbol1=str(self.symbol.lower())
           print(self.symbol,self.symbol1)
           self.C_score.setText("Captain: {}".format(msg1[4]))
           self.G_score.setText("General: {}".format(msg1[5]))
           captain_new_score=int(msg1[4])  #Allocate new scores after move is made
           general_new_score=int(msg1[5])  
           print(captain_new_score,general_new_score)
           self.row=int(msg1[2])+1
           self.col=int(msg1[3])+1  
           self.grid.addWidget(self.glabel,self.row,self.col)
           self.glabel.setText(self.symbol1)    
           print(self.row,self.col)
           if captain_new_score==(self.ScoreCaptain+1):      
               self.ScoreCaptain+=1
               self.grid.addWidget(self.glabel,self.row,self.col)
               self.glabel.setText(self.symbol)
           elif captain_new_score==(self.ScoreCaptain+2):
               self.ScoreCaptain+=2
               self.grid.addWidget(self.glabel,self.row,self.col)
               self.glabel.setText(self.symbol) 
           elif general_new_score==(self.ScoreGeneral+1):
                self.ScoreGeneral+=1
                self.grid.addWidget(self.glabel,self.row,self.col)
                self.glabel.setText(self.symbol)
           elif general_new_score==(self.ScoreGeneral+2):
                self.ScoreGeneral+=2
                self.grid.addWidget(self.glabel,self.row,self.col)
                self.glabel.setText(self.symbol)
           elif captain_new_score==self.ScoreCaptain :
                self.grid.addWidget(self.glabel,self.row,self.col)
                self.glabel.setText(self.symbol1)   
           elif general_new_score==self.ScoreGeneral :
                self.grid.addWidget(self.glabel,self.row,self.col)
                self.glabel.setText(self.symbol1)   


       if msg1[0]== "game over":
            if self.roles=='C':
                if msg1[1]=='C':
                    self.textedit.append("game over,W")
                elif msg1[1]=='T':
                   self.textedit.append("game over,T")
                elif msg1[0]=='G':
                  self.textedit.append("game over,L")
            if self.roles=='G':
                if msg1[1]=='G':
                    self.textedit.append("game over,W")
                elif msg1[1]=='T':
                   self.textedit.append("game over,T")
                elif msg1[0]=='G':
                  self.textedit.append("game over,L")
                  

    def Connect(self):   # function to connect to server
        '''try:
                host=self.server.text()
                self.connect_to_server(host)
                self.textedit.append(">> user connected")

                #self.loop_thread2.start()
        except:
                self.textedit.append('Error connecting to server!')
                self.server.clear()
        finally:
            self.textedit.update()
            self.textedit.show()'''
        while True:
            try:
                host=self.server.text()
                self.connect_to_server(host)
                self.textedit.append(">> user connected")
                msg = self.receive_message()
                if len(msg):
                    if msg=="new game,C":
                        self.roles="C"
                        self.role.setText("C")
                        self.role.setFont(QFont('Times New Roman',10,2))
                    if msg=="new game,G":
                        self.roles="G"
                        self.role.setText('G')
                        self.role.setFont(QFont('Times New Roman',10,2))
                msg = self.receive_message()
                if len(msg):
                    if msg=="your move":
                        self.textedit.append("your move")
                        self.play1.setEnabled(True)
                        self.textedit.update()
                        self.textedit.show()
                    if msg=="opponents move":
                        self.textedit.append("opponents move\nwait")
                        #self.play1.setEnabled(False)
                        self.textedit.update() 
                        self.textedit.show()
                        
                break
            except:
                self.textedit.append('Error connecting to server!')
            self.textedit.update()
            self.textedit.show()
            
   

    
def main():
    app = QApplication(sys.argv)
    thread_widget = BattleShip()		# create MyWidget object
    thread_widget.show()
    sys.exit(app.exec_())

main()