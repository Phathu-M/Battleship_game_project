# MDXPHA011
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
            if len(msg): 
               self.signal.emit(str(msg))
            else: break

    def Connecthost(self,host):    # connect to server.
       self.connect_to_server(host)

    def moveentered(self,text):    # send messages to server
       self.send_message(text)
