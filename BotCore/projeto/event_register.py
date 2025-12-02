from PyQt5 import QtCore, QtGui, QtWidgets
import MySQLdb as mdb
import random
import string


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
        self.widget.setEnabled(True)
        self.widget.setGeometry(QtCore.QRect(0, 0, 1280, 720))
        self.widget.setStyleSheet("background-color: rgb(16, 0, 43);")
        self.widget.setObjectName("widget")
        self.label_2 = QtWidgets.QLabel(self.widget)
        self.label_2.setGeometry(QtCore.QRect(560, 40, 161, 161))
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap(".\projeto\logo.png"))
        self.label_2.setScaledContents(True)
        self.label_2.setObjectName("label_2")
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
"    background: #8ac926;\n"
"    border: 5px solid #8ac926;\n"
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
"    color: #8ac926;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: transparent;\n"
"    color: #8ac926;\n"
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
        self.pushButton_10.setObjectName("pushButton_10")
        self.label = QtWidgets.QLabel(self.widget)
        self.label.setGeometry(QtCore.QRect(380, 190, 521, 131))
        self.label.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
" min-height: 40px;\n"
"padding: 12px 14px;\n"
"text-align: center;")
        self.label.setObjectName("label")
        self.dateEdit = QtWidgets.QDateEdit(self.widget)
        self.dateEdit.setGeometry(QtCore.QRect(600, 440, 411, 74))
        self.dateEdit.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 25px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 25pt \"Poppins Black\";\n"
"    min-height: 40px;\n"
"    padding: 12px 14px;\n"
"    text-align: center;\n"
"\n"
"")
        self.dateEdit.setObjectName("dateEdit")
        self.lineEdit = QtWidgets.QLineEdit(self.widget)
        self.lineEdit.setGeometry(QtCore.QRect(600, 310, 411, 74))
        self.lineEdit.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 25px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 25pt \"Poppins Black\";\n"
"    min-height: 40px;\n"
"    padding: 12px 14px;\n"
"    text-align: center;\n"
"\n"
"")
        self.lineEdit.setObjectName("lineEdit")
        self.label_3 = QtWidgets.QLabel(self.widget)
        self.label_3.setGeometry(QtCore.QRect(270, 300, 291, 51))
        self.label_3.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(self.widget)
        self.label_4.setGeometry(QtCore.QRect(270, 340, 221, 51))
        self.label_4.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_4.setObjectName("label_4")
        self.label_5 = QtWidgets.QLabel(self.widget)
        self.label_5.setGeometry(QtCore.QRect(270, 430, 291, 51))
        self.label_5.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_5.setObjectName("label_5")
        self.label_6 = QtWidgets.QLabel(self.widget)
        self.label_6.setGeometry(QtCore.QRect(270, 470, 221, 51))
        self.label_6.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_6.setObjectName("label_6")
        self.label_2.raise_()
        self.pushButton_9.raise_()
        self.pushButton_10.raise_()
        self.label.raise_()
        self.dateEdit.raise_()
        self.lineEdit.raise_()
        self.label_4.raise_()
        self.label_3.raise_()
        self.label_6.raise_()
        self.label_5.raise_()
        BotCore.setCentralWidget(self.centralwidget)

        self.retranslateUi(BotCore)
        QtCore.QMetaObject.connectSlotsByName(BotCore)

    def retranslateUi(self, BotCore):
        _translate = QtCore.QCoreApplication.translate
        BotCore.setWindowTitle(_translate("BotCore", "BotCore"))
        self.pushButton_9.setText(_translate("BotCore", "REGISTRAR"))
        self.pushButton_10.setText(_translate("BotCore", "CANCELAR"))
        self.label.setText(_translate("BotCore", "<html><head/><body><p align=\"center\">REGISTRAR EVENTO</p><p align=\"center\"><br/></p></body></html>"))
        self.label_3.setText(_translate("BotCore", "<html><head/><body><p align=\"center\"><span style=\" font-size:28pt;\">INSIRA O NOME DO EVENTO</span></p></body></html>"))
        self.label_4.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:28pt;\">DO EVENTO</span></p></body></html>"))
        self.label_5.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:28pt;\">INSIRA A DATA</span></p></body></html>"))
        self.label_6.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:28pt;\">DO EVENTO</span></p></body></html>"))

class EventoWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_BotCore()
        self.ui.setupUi(self)
        
        self.ui.pushButton_9.clicked.connect(self.registrar_evento)
        self.ui.pushButton_10.clicked.connect(self.close)
        
    def gerar_id_evento(self, nome):
        prefixo = nome[:3].upper().ljust(3, 'X')
        sufixo = ''.join(random.choices(string.ascii_uppercase + string.digits, k=3))
        return prefixo + sufixo
        
    def registrar_evento(self):
        nome = self.ui.lineEdit.text().strip()
        data = self.ui.dateEdit.date().toString("yyyy-MM-dd")
        
        if not nome:
            QtWidgets.QMessageBox.warning(self, "Aviso", "Preencha o nome do evento!")
            return
            
        try:
            db = mdb.connect(
                host="localhost",
                user="root",
                passwd="",
                db="botcore"
            )
            cursor = db.cursor()
            
            # Verificar se evento já existe
            cursor.execute("SELECT nome_evento FROM Evento WHERE nome_evento = %s", (nome,))
            if cursor.fetchone():
                QtWidgets.QMessageBox.warning(self, "Erro", "Evento já cadastrado!")
                return
                
            # Gerar ID
            id_evento = self.gerar_id_evento(nome)
            
            # Inserir no banco
            cursor.execute(
                "INSERT INTO Evento (ID_evento, nome_evento, data_evento) VALUES (%s, %s, %s)",
                (id_evento, nome, data)
            )
            db.commit()
            
            QtWidgets.QMessageBox.information(self, "Sucesso", "Evento registrado com sucesso!")
            self.close()
            
        except mdb.Error as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro no banco: {str(e)}')
            if db: db.rollback()
        finally:
            if 'cursor' in locals(): cursor.close()
            if 'db' in locals(): db.close()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    BotCore = QtWidgets.QMainWindow()
    ui = Ui_BotCore()
    ui.setupUi(BotCore)
    BotCore.show()
    sys.exit(app.exec_())