from PyQt5 import QtCore, QtGui, QtWidgets
from event_register import EventoWindow
from team_register import EquipeWindow
from evaluation import EvaluationWindow
from ranking import RankingWindow
from team_view import EquipeListWindow
from event_view import EventoListWindow
import MySQLdb as mdb

class Ui_BotCore(object):
    def setupUi(self, BotCore):
        BotCore.setObjectName("BotCore")
        BotCore.resize(1280, 718)
        BotCore.setFixedSize(1280, 718)  # Impede redimensionamento
        font = QtGui.QFont()
        font.setFamily("Montserrat")
        font.setPointSize(10)
        font.setBold(True)
        font.setWeight(75)
        BotCore.setFont(font)
        BotCore.setMouseTracking(False)
        BotCore.setTabletTracking(False)
        self.centralwidget = QtWidgets.QWidget(BotCore)
        self.centralwidget.setEnabled(True)
        self.centralwidget.setObjectName("centralwidget")
        self.widget = QtWidgets.QWidget(self.centralwidget)
        self.widget.setGeometry(QtCore.QRect(0, 0, 1280, 720))
        self.widget.setStyleSheet("background-color: rgb(16, 0, 43);")
        self.widget.setObjectName("widget")
        self.label_2 = QtWidgets.QLabel(self.widget)
        self.label_2.setGeometry(QtCore.QRect(560, 40, 161, 161))
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap(".\projeto\logo.png"))
        self.label_2.setScaledContents(True)
        self.label_2.setObjectName("label_2")
        self.pushButton_3 = QtWidgets.QPushButton(self.widget)
        self.pushButton_3.setGeometry(QtCore.QRect(460, 310, 361, 74))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(25)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(10)
        self.pushButton_3.setFont(font)
        self.pushButton_3.setAutoFillBackground(False)
        self.pushButton_3.setStyleSheet("QPushButton {\n"
"    background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 25px;\n"
"    color: #10002B;\n"
"    font: 87 25pt \"Poppins Black\";\n"
"    min-height: 40px;\n"
"    padding: 12px 14px;\n"
"    text-align: center;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: transparent;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: transparent;\n"
"    color: #FFFFFF;\n"
"    opacity: 0.5;\n"
"}\n"
"")
        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_4 = QtWidgets.QPushButton(self.widget)
        self.pushButton_4.setGeometry(QtCore.QRect(50, 310, 361, 74))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(25)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(10)
        self.pushButton_4.setFont(font)
        self.pushButton_4.setAutoFillBackground(False)
        self.pushButton_4.setStyleSheet("QPushButton {\n"
"    background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 25px;\n"
"    color: #10002B;\n"
"    font: 87 25pt \"Poppins Black\";\n"
"    min-height: 40px;\n"
"    padding: 12px 14px;\n"
"    text-align: center;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: transparent;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: transparent;\n"
"    color: #FFFFFF;\n"
"    opacity: 0.5;\n"
"}\n"
"")
        self.pushButton_4.setObjectName("pushButton_4")
        self.pushButton_5 = QtWidgets.QPushButton(self.widget)
        self.pushButton_5.setGeometry(QtCore.QRect(870, 310, 361, 74))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(25)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(10)
        self.pushButton_5.setFont(font)
        self.pushButton_5.setAutoFillBackground(False)
        self.pushButton_5.setStyleSheet("QPushButton {\n"
"    background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 25px;\n"
"    color: #10002B;\n"
"    font: 87 25pt \"Poppins Black\";\n"
"    min-height: 40px;\n"
"    padding: 12px 14px;\n"
"    text-align: center;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: transparent;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: transparent;\n"
"    color: #FFFFFF;\n"
"    opacity: 0.5;\n"
"}\n"
"")
        self.pushButton_5.setObjectName("pushButton_5")
        self.pushButton_6 = QtWidgets.QPushButton(self.widget)
        self.pushButton_6.setGeometry(QtCore.QRect(50, 440, 361, 74))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(25)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(10)
        self.pushButton_6.setFont(font)
        self.pushButton_6.setAutoFillBackground(False)
        self.pushButton_6.setStyleSheet("QPushButton {\n"
"    background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 25px;\n"
"    color: #10002B;\n"
"    font: 87 25pt \"Poppins Black\";\n"
"    min-height: 40px;\n"
"    padding: 12px 14px;\n"
"    text-align: center;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: transparent;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: transparent;\n"
"    color: #FFFFFF;\n"
"    opacity: 0.5;\n"
"}\n"
"")
        self.pushButton_6.setObjectName("pushButton_6")
        self.pushButton_7 = QtWidgets.QPushButton(self.widget)
        self.pushButton_7.setGeometry(QtCore.QRect(460, 440, 361, 74))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(25)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(10)
        self.pushButton_7.setFont(font)
        self.pushButton_7.setAutoFillBackground(False)
        self.pushButton_7.setStyleSheet("QPushButton {\n"
"    background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 25px;\n"
"    color: #10002B;\n"
"    font: 87 25pt \"Poppins Black\";\n"
"    min-height: 40px;\n"
"    padding: 12px 14px;\n"
"    text-align: center;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: transparent;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: transparent;\n"
"    color: #FFFFFF;\n"
"    opacity: 0.5;\n"
"}\n"
"")
        self.pushButton_7.setObjectName("pushButton_7")
        self.pushButton_8 = QtWidgets.QPushButton(self.widget)
        self.pushButton_8.setGeometry(QtCore.QRect(870, 440, 361, 74))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(25)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(10)
        self.pushButton_8.setFont(font)
        self.pushButton_8.setAutoFillBackground(False)
        self.pushButton_8.setStyleSheet("QPushButton {\n"
"    background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 25px;\n"
"    color: #10002B;\n"
"    font: 87 25pt \"Poppins Black\";\n"
"    min-height: 40px;\n"
"    padding: 12px 14px;\n"
"    text-align: center;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: transparent;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: transparent;\n"
"    color: #FFFFFF;\n"
"    opacity: 0.5;\n"
"}\n"
"")
        self.pushButton_8.setObjectName("pushButton_8")
        self.pushButton_9 = QtWidgets.QPushButton(self.widget)
        self.pushButton_9.setGeometry(QtCore.QRect(270, 570, 331, 74))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(25)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(10)
        self.pushButton_9.setFont(font)
        self.pushButton_9.setAutoFillBackground(False)
        self.pushButton_9.setStyleSheet("QPushButton {\n"
"    background: #bc4749;\n"
"    border: 5px solid #bc4749;\n"
"    border-radius: 25px;\n"
"    color: #FFFFFF;\n"
"    font: 87 25pt \"Poppins Black\";\n"
"    min-height: 40px;\n"
"    padding: 12px 14px;\n"
"    text-align: center;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: transparent;\n"
"    color: #bc4749;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: transparent;\n"
"    color: #bc4749;\n"
"    opacity: 0.5;\n"
"}\n"
"")
        self.pushButton_9.setObjectName("pushButton_9")
        self.pushButton_10 = QtWidgets.QPushButton(self.widget)
        self.pushButton_10.setGeometry(QtCore.QRect(680, 570, 331, 74))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(25)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(10)
        self.pushButton_10.setFont(font)
        self.pushButton_10.setAutoFillBackground(False)
        self.pushButton_10.setStyleSheet("QPushButton {\n"
"    background: #ffca3a;\n"
"    border: 5px solid #ffca3a;\n"
"    border-radius: 25px;\n"
"    color: #FFFFFF;\n"
"    font: 87 25pt \"Poppins Black\";\n"
"    min-height: 40px;\n"
"    padding: 12px 14px;\n"
"    text-align: center;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: transparent;\n"
"    color: #ffca3a;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: transparent;\n"
"    color: #ffca3a;\n"
"    opacity: 0.5;\n"
"}\n"
"")
        self.pushButton_10.setObjectName("pushButton_10")
        self.label = QtWidgets.QLabel(self.widget)
        self.label.setGeometry(QtCore.QRect(390, 180, 481, 131))
        self.label.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
" min-height: 40px;\n"
"padding: 12px 14px;\n"
"text-align: center;")
        self.label.setObjectName("label")
        BotCore.setCentralWidget(self.centralwidget)

        self.retranslateUi(BotCore)
        QtCore.QMetaObject.connectSlotsByName(BotCore)

    def retranslateUi(self, BotCore):
        _translate = QtCore.QCoreApplication.translate
        BotCore.setWindowTitle(_translate("BotCore", "BotCore"))
        self.pushButton_3.setText(_translate("BotCore", "AVALIAÇÃO"))
        self.pushButton_4.setText(_translate("BotCore", "REGISTRAR EVENTO"))
        self.pushButton_5.setText(_translate("BotCore", "VER EVENTOS"))
        self.pushButton_6.setText(_translate("BotCore", "REGISTRAR EQUIPE"))
        self.pushButton_7.setText(_translate("BotCore", "RANKING"))
        self.pushButton_8.setText(_translate("BotCore", "VER EQUIPES"))
        self.pushButton_9.setText(_translate("BotCore", "SAIR"))
        self.pushButton_10.setText(_translate("BotCore", "LOGOUT"))
        self.label.setText(_translate("BotCore", "<html><head/><body><p align=\"center\">MENU PRINCIPAL</p></body></html>"))

class MainMenuWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_BotCore()
        self.ui.setupUi(self)
        
        # Conectar botões
        self.ui.pushButton_3.clicked.connect(self.abrir_avaliacao)
        self.ui.pushButton_4.clicked.connect(self.abrir_registro_evento)
        self.ui.pushButton_5.clicked.connect(self.abrir_ver_eventos)
        self.ui.pushButton_6.clicked.connect(self.abrir_registro_equipe)
        self.ui.pushButton_7.clicked.connect(self.abrir_ranking)
        self.ui.pushButton_8.clicked.connect(self.abrir_ver_equipes)
        self.ui.pushButton_9.clicked.connect(QtWidgets.qApp.quit)

    def abrir_ranking(self):
        try:
            db = mdb.connect(
                host="localhost",
                user="root",
                passwd="",
                db="botcore"
            )
            cursor = db.cursor()
            cursor.execute("SELECT ID_evento, nome_evento FROM Evento")
            eventos = cursor.fetchall()
            
            if not eventos:
                QtWidgets.QMessageBox.warning(self, "Aviso", "Nenhum evento cadastrado!")
                return
                
            event_list = [f"{nome} - {id}" for id, nome in eventos]
            evento_escolhido, ok = QtWidgets.QInputDialog.getItem(
                self, "Selecionar Evento", "Escolha um evento:", event_list, 0, False
            )
            
            if ok and evento_escolhido:
                id_evento = evento_escolhido.split(" - ")[1]
                self.ranking_window = RankingWindow(id_evento)
                self.ranking_window.show()
                
        except mdb.Error as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro de conexão: {str(e)}')
        finally:
            if 'cursor' in locals(): cursor.close()
            if 'db' in locals(): db.close()

    def abrir_avaliacao(self):
        try:
            db = mdb.connect(
                host="localhost",
                user="root",
                passwd="",
                db="botcore"
            )
            cursor = db.cursor()
            cursor.execute("SELECT ID_equipe, nome_equipe FROM Equipe")
            equipes = cursor.fetchall()
            
            if not equipes:
                QtWidgets.QMessageBox.warning(self, "Aviso", "Nenhuma equipe cadastrada!")
                return
                
            lista_equipes = [f"{nome} - {id}" for id, nome in equipes]
            equipe_escolhida, ok = QtWidgets.QInputDialog.getItem(
                self, "Selecionar Equipe", "Escolha uma equipe:", lista_equipes, 0, False
            )
            
            if ok and equipe_escolhida:
                rodada, ok = QtWidgets.QInputDialog.getItem(
                    self, "Selecionar Rodada", "Escolha a rodada:", ["1", "2", "3"], 0, False
                )
                if ok and rodada:
                    id_equipe = equipe_escolhida.split(" - ")[1]
                    self.avaliacao_window = EvaluationWindow(id_equipe, int(rodada))
                    self.avaliacao_window.show()
                    
        except mdb.Error as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro de conexão: {str(e)}')
        finally:
            if 'cursor' in locals(): cursor.close()
            if 'db' in locals(): db.close()
        
    def abrir_registro_evento(self):
        self.evento_window = EventoWindow()
        self.evento_window.show()
    
    def abrir_ver_equipes(self):
        self.evento_window = EquipeListWindow()
        self.evento_window.show()

    def abrir_ver_eventos(self):
        self.evento_window = EventoListWindow()
        self.evento_window.show()
        
    def abrir_registro_equipe(self):
        try:
            db = mdb.connect(
                host="localhost",
                user="root",
                passwd="",
                db="botcore"
            )
            cursor = db.cursor()
            cursor.execute("SELECT ID_evento, nome_evento FROM Evento")
            eventos = cursor.fetchall()
            
            if not eventos:
                QtWidgets.QMessageBox.warning(self, "Aviso", "Nenhum evento cadastrado!")
                return
                
            # Criar diálogo de seleção
            event_list = [f"{nome} - {id}" for id, nome in eventos]
            evento_escolhido, ok = QtWidgets.QInputDialog.getItem(
                self, "Selecionar Evento", "Escolha um evento:", event_list, 0, False
            )
            
            if ok and evento_escolhido:
                id_evento = evento_escolhido.split(" - ")[1]
                self.equipe_window = EquipeWindow(id_evento)
                self.equipe_window.show()
                
        except mdb.Error as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro de conexão: {str(e)}')
        finally:
            if 'cursor' in locals(): cursor.close()
            if 'db' in locals(): db.close()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    mainWindow = MainMenuWindow()
    mainWindow.show()
    sys.exit(app.exec_())
    BotCore = QtWidgets.QMainWindow()
    ui = Ui_BotCore()
    ui.setupUi(BotCore)
    BotCore.show()