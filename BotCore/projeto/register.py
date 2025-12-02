from PyQt5 import QtCore, QtGui, QtWidgets
import MySQLdb as mdb
import sys
import traceback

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
        self.widget.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.widget.setObjectName("widget")
        self.pushButton_2 = QtWidgets.QPushButton(self.widget)
        self.pushButton_2.setGeometry(QtCore.QRect(460, 540, 361, 111))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(36)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(10)
        self.pushButton_2.setFont(font)
        self.pushButton_2.setAutoFillBackground(False)
        self.pushButton_2.setStyleSheet("QPushButton {\n"
"    background: #10002B;\n"
"    border: 5px solid #10002B;\n"
"    border-radius: 25px;\n"
"    color: #FFFFFF;\n"
"    font: 87 36pt \"Poppins Black\";\n"
"    min-height: 40px;\n"
"    padding: 12px 14px;\n"
"    text-align: center;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: transparent;\n"
"    color: #10002B;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: transparent;\n"
"    color: #10002B;\n"
"    opacity: 0.5;\n"
"}\n"
"")
        self.pushButton_2.setObjectName("pushButton_2")
        self.label = QtWidgets.QLabel(self.widget)
        self.label.setGeometry(QtCore.QRect(370, 180, 541, 81))
        self.label.setStyleSheet("color: #10002B;\n"
"font: 87 36pt \"Poppins Black\";\n"
"min-height: 40px;\n"
"padding: 12px 14px;\n"
"text-align: center;")
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.widget)
        self.label_2.setGeometry(QtCore.QRect(560, 40, 161, 161))
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap(".\projeto\logorx.png"))
        self.label_2.setScaledContents(True)
        self.label_2.setObjectName("label_2")
        self.lineEdit = QtWidgets.QLineEdit(self.widget)
        self.lineEdit.setGeometry(QtCore.QRect(390, 280, 501, 101))
        self.lineEdit.setStyleSheet(" border: 5px solid #10002B;\n"
" border-radius: 25px;\n"
"font: 25 28pt \"Poppins Light\";\n"
"min-height: 40px;\n"
"padding: 12px 14px;\n"
"text-align: center;\n"
" background-color: transparent;\n"
" color: #10002B;\n"
"QLineEdit::placeholder {\n"
"    color: #666666;\n"
"    opacity: 0.7;\n"
"}")
        self.lineEdit.setObjectName("lineEdit")
        self.lineEdit_2 = QtWidgets.QLineEdit(self.widget)
        self.lineEdit_2.setGeometry(QtCore.QRect(390, 410, 501, 101))
        self.lineEdit_2.setStyleSheet(" border: 5px solid #10002B;\n"
" border-radius: 25px;\n"
"font: 25 28pt \"Poppins Light\";\n"
" min-height: 40px;\n"
" padding: 12px 14px;\n"
"text-align: center;\n"
" background-color: transparent;\n"
" color: #10002B;\n"
"QLineEdit::placeholder {\n"
"    color: #666666;\n"
"    opacity: 0.7;\n"
"}")
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.label_2.raise_()
        self.pushButton_2.raise_()
        self.label.raise_()
        self.lineEdit.raise_()
        self.lineEdit_2.raise_()
        BotCore.setCentralWidget(self.centralwidget)

        self.retranslateUi(BotCore)
        QtCore.QMetaObject.connectSlotsByName(BotCore)

    def retranslateUi(self, BotCore):
        _translate = QtCore.QCoreApplication.translate
        BotCore.setWindowTitle(_translate("BotCore", "BotCore"))
        self.pushButton_2.setText(_translate("BotCore", "REGISTRAR"))
        self.label.setToolTip(_translate("BotCore", "<html><head/><body><p align=\"center\"><br/></p></body></html>"))
        self.label.setWhatsThis(_translate("BotCore", "<html><head/><body><p align=\"center\"><br/></p></body></html>"))
        self.label.setText(_translate("BotCore", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'Poppins Black\'; font-size:36pt; font-weight:80; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">CRIE SUA CONTA</p></body></html>"))
        self.lineEdit.setPlaceholderText(_translate("BotCore", "Crie seu usuário"))
        self.lineEdit_2.setPlaceholderText(_translate("BotCore", "Crie sua senha"))

class RegisterWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_BotCore()
        self.ui.setupUi(self)
        
        self.ui.lineEdit.setPlaceholderText("Crie seu usuário")
        self.ui.lineEdit_2.setPlaceholderText("Crie sua senha")
        self.ui.lineEdit_2.setEchoMode(QtWidgets.QLineEdit.Password)
        self.ui.pushButton_2.clicked.connect(self.registrar_usuario)
        
        self.db = None
        self.cursor = None

    def conectar_banco(self):
        try:
            self.db = mdb.connect(
                host="localhost",
                user="root",
                passwd="",
                db="botcore"
            )
            self.cursor = self.db.cursor()
            return True
            
        except mdb.Error as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', 
                f'Falha na conexão com o banco:\n{str(e)}')
            return False

    def registrar_usuario(self):
        username = self.ui.lineEdit.text().strip()
        senha = self.ui.lineEdit_2.text().strip()

        if not username or not senha:
            QtWidgets.QMessageBox.warning(self, 'Aviso', 'Preencha todos os campos!')
            return

        try:
            if not self.conectar_banco():
                return

            self.cursor.execute("SELECT username FROM Usuario WHERE username = %s", (username,))
            if self.cursor.fetchone():
                QtWidgets.QMessageBox.warning(self, 'Erro', 'Usuário já existe!')
                return

            self.cursor.execute(
                "INSERT INTO Usuario (username, senha) VALUES (%s, %s)",
                (username, senha)
            )
            self.db.commit()
            
            QtWidgets.QMessageBox.information(self, 'Sucesso', 'Usuário cadastrado!')
            self.close()

        except mdb.Error as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', 
                f'Erro no banco de dados:\n{str(e)}')
            if self.db:
                self.db.rollback()
            
        finally:
            if self.cursor:
                self.cursor.close()
            if self.db and self.db.open:
                self.db.close()

if __name__ == "__main__":
    sys._excepthook = sys.excepthook 
    def exception_hook(exctype, value, traceback):
        print(exctype, value, traceback)
        sys._excepthook(exctype, value, traceback)
        sys.exit(1)
    sys.excepthook = exception_hook
    
    try:
        app = QtWidgets.QApplication(sys.argv)
        window = RegisterWindow()
        window.show()
        sys.exit(app.exec_())
    except Exception as e:
        print(f"Erro crítico: {str(e)}")
        traceback.print_exc()
        sys.exit(1)