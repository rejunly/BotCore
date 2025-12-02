from PyQt5 import QtCore, QtGui, QtWidgets
from register import RegisterWindow
from login import LoginWindow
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
        self.pushButton = QtWidgets.QPushButton(self.widget)
        self.pushButton.setGeometry(QtCore.QRect(460, 420, 361, 111))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(36)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(10)
        self.pushButton.setFont(font)
        self.pushButton.setAutoFillBackground(False)
        self.pushButton.setStyleSheet("QPushButton {\n"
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
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(self.widget)
        self.pushButton_2.setGeometry(QtCore.QRect(460, 550, 361, 111))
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
        self.label.setGeometry(QtCore.QRect(420, 30, 441, 81))
        self.label.setStyleSheet("color: #10002B;\n"
"font: 87 36pt \"Poppins Black\";\n"
"min-height: 40px;\n"
"padding: 12px 14px;\n"
"text-align: center;")
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.widget)
        self.label_2.setGeometry(QtCore.QRect(440, 60, 400, 400))
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap(".\projeto\logorx.png"))
        self.label_2.setScaledContents(True)
        self.label_2.setObjectName("label_2")
        self.label_2.raise_()
        self.pushButton.raise_()
        self.pushButton_2.raise_()
        self.label.raise_()
        BotCore.setCentralWidget(self.centralwidget)

        self.retranslateUi(BotCore)
        QtCore.QMetaObject.connectSlotsByName(BotCore)

    def retranslateUi(self, BotCore):
        _translate = QtCore.QCoreApplication.translate
        BotCore.setWindowTitle(_translate("BotCore", "BotCore"))
        self.pushButton.setText(_translate("BotCore", "LOGIN"))
        self.pushButton_2.setText(_translate("BotCore", "REGISTRE-SE"))
        self.label.setToolTip(_translate("BotCore", "<html><head/><body><p align=\"center\"><br/></p></body></html>"))
        self.label.setWhatsThis(_translate("BotCore", "<html><head/><body><p align=\"center\"><br/></p></body></html>"))
        self.label.setText(_translate("BotCore", "<html><head/><body><p>BEM-VINDO AO</p></body></html>"))

class WelcomeWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_BotCore()
        self.ui.setupUi(self)
        
        self.ui.pushButton.clicked.connect(self.abrir_login)
        self.ui.pushButton_2.clicked.connect(self.abrir_registro)

    def abrir_registro(self):
        self.register_window = RegisterWindow()
        self.register_window.show()

    def abrir_login(self):
        self.register_window = LoginWindow()
        self.register_window.show()

if __name__ == "__main__":
    sys._excepthook = sys.excepthook 
    def exception_hook(exctype, value, traceback):
        print(exctype, value, traceback)
        sys._excepthook(exctype, value, traceback)
        sys.exit(1)
    sys.excepthook = exception_hook
    
    try:
        app = QtWidgets.QApplication(sys.argv)
        mainWindow = WelcomeWindow()
        mainWindow.show()
        sys.exit(app.exec_())
    except Exception as e:
        print(f"Erro crítico: {str(e)}")
        traceback.print_exc()
        sys.exit(1)