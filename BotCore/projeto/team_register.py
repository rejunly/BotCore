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
        self.label_2.setGeometry(QtCore.QRect(560, 30, 161, 161))
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap(".\projeto\logo.png"))
        self.label_2.setScaledContents(True)
        self.label_2.setObjectName("label_2")
        self.registrar = QtWidgets.QPushButton(self.widget)
        self.registrar.setGeometry(QtCore.QRect(270, 580, 331, 74))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(25)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(10)
        self.registrar.setFont(font)
        self.registrar.setAutoFillBackground(False)
        self.registrar.setStyleSheet("QPushButton {\n"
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
        self.registrar.setObjectName("registrar")
        self.cancelar = QtWidgets.QPushButton(self.widget)
        self.cancelar.setGeometry(QtCore.QRect(680, 580, 331, 74))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(25)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(10)
        self.cancelar.setFont(font)
        self.cancelar.setAutoFillBackground(False)
        self.cancelar.setStyleSheet("QPushButton {\n"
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
        self.cancelar.setObjectName("cancelar")
        self.label = QtWidgets.QLabel(self.widget)
        self.label.setGeometry(QtCore.QRect(380, 170, 521, 121))
        self.label.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"")
        self.label.setObjectName("label")
        self.Nome_Da_Equipe = QtWidgets.QLineEdit(self.widget)
        self.Nome_Da_Equipe.setGeometry(QtCore.QRect(120, 330, 301, 51))
        self.Nome_Da_Equipe.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 20px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"\n"
"\n"
"")
        self.Nome_Da_Equipe.setText("")
        self.Nome_Da_Equipe.setObjectName("Nome_Da_Equipe")
        self.label_4 = QtWidgets.QLabel(self.widget)
        self.label_4.setGeometry(QtCore.QRect(120, 270, 301, 51))
        self.label_4.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_4.setObjectName("label_4")
        self.label_5 = QtWidgets.QLabel(self.widget)
        self.label_5.setGeometry(QtCore.QRect(490, 270, 301, 51))
        self.label_5.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_5.setObjectName("label_5")
        self.label_6 = QtWidgets.QLabel(self.widget)
        self.label_6.setGeometry(QtCore.QRect(860, 270, 301, 51))
        self.label_6.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_6.setObjectName("label_6")
        self.orientador = QtWidgets.QLineEdit(self.widget)
        self.orientador.setGeometry(QtCore.QRect(860, 330, 301, 51))
        self.orientador.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 20px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"\n"
"\n"
"")
        self.orientador.setText("")
        self.orientador.setObjectName("orientador")
        self.instituicao = QtWidgets.QLineEdit(self.widget)
        self.instituicao.setGeometry(QtCore.QRect(490, 330, 301, 51))
        self.instituicao.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 20px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"\n"
"\n"
"")
        self.instituicao.setText("")
        self.instituicao.setObjectName("instituicao")
        self.label_7 = QtWidgets.QLabel(self.widget)
        self.label_7.setGeometry(QtCore.QRect(120, 420, 231, 51))
        self.label_7.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_7.setObjectName("label_7")
        self.capitao = QtWidgets.QLineEdit(self.widget)
        self.capitao.setGeometry(QtCore.QRect(120, 480, 231, 51))
        self.capitao.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 20px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"\n"
"\n"
"")
        self.capitao.setText("")
        self.capitao.setObjectName("capitao")
        self.integrante3_2 = QtWidgets.QLineEdit(self.widget)
        self.integrante3_2.setGeometry(QtCore.QRect(930, 480, 231, 51))
        self.integrante3_2.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 20px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"\n"
"\n"
"")
        self.integrante3_2.setText("")
        self.integrante3_2.setObjectName("integrante3_2")
        self.integrante2 = QtWidgets.QLineEdit(self.widget)
        self.integrante2.setGeometry(QtCore.QRect(390, 480, 231, 51))
        self.integrante2.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 20px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"\n"
"\n"
"")
        self.integrante2.setText("")
        self.integrante2.setObjectName("integrante2")
        self.integrante3 = QtWidgets.QLineEdit(self.widget)
        self.integrante3.setGeometry(QtCore.QRect(660, 480, 231, 51))
        self.integrante3.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 20px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"\n"
"\n"
"")
        self.integrante3.setText("")
        self.integrante3.setObjectName("integrante3")
        self.label_8 = QtWidgets.QLabel(self.widget)
        self.label_8.setGeometry(QtCore.QRect(390, 420, 231, 51))
        self.label_8.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_8.setObjectName("label_8")
        self.label_9 = QtWidgets.QLabel(self.widget)
        self.label_9.setGeometry(QtCore.QRect(660, 420, 231, 51))
        self.label_9.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_9.setObjectName("label_9")
        self.label_10 = QtWidgets.QLabel(self.widget)
        self.label_10.setGeometry(QtCore.QRect(930, 430, 231, 51))
        self.label_10.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_10.setObjectName("label_10")
        self.registrar.raise_()
        self.cancelar.raise_()
        self.label.raise_()
        self.Nome_Da_Equipe.raise_()
        self.label_4.raise_()
        self.label_5.raise_()
        self.label_6.raise_()
        self.orientador.raise_()
        self.instituicao.raise_()
        self.label_7.raise_()
        self.capitao.raise_()
        self.integrante3_2.raise_()
        self.integrante2.raise_()
        self.integrante3.raise_()
        self.label_8.raise_()
        self.label_9.raise_()
        self.label_10.raise_()
        self.label_2.raise_()
        BotCore.setCentralWidget(self.centralwidget)

        self.retranslateUi(BotCore)
        QtCore.QMetaObject.connectSlotsByName(BotCore)

    def retranslateUi(self, BotCore):
        _translate = QtCore.QCoreApplication.translate
        BotCore.setWindowTitle(_translate("BotCore", "BotCore"))
        self.registrar.setText(_translate("BotCore", "REGISTRAR"))
        self.cancelar.setText(_translate("BotCore", "CANCELAR"))
        self.label.setText(_translate("BotCore", "<html><head/><body><p align=\"center\">REGISTRAR EQUIPE</p></body></html>"))
        self.label_4.setText(_translate("BotCore", "<html><head/><body><p align=\"center\"><span style=\" font-size:26pt;\">NOME DA EQUIPE</span></p></body></html>"))
        self.label_5.setText(_translate("BotCore", "<html><head/><body><p align=\"center\"><span style=\" font-size:26pt;\">INSTITUIÇÃO</span></p></body></html>"))
        self.label_6.setText(_translate("BotCore", "<html><head/><body><p align=\"center\"><span style=\" font-size:26pt;\">ORIENTADOR</span></p></body></html>"))
        self.label_7.setText(_translate("BotCore", "<html><head/><body><p align=\"center\"><span style=\" font-size:26pt;\">CAPITÃO</span></p></body></html>"))
        self.label_8.setText(_translate("BotCore", "<html><head/><body><p align=\"center\"><span style=\" font-size:26pt;\">INTEGRANTE</span></p></body></html>"))
        self.label_9.setText(_translate("BotCore", "<html><head/><body><p align=\"center\"><span style=\" font-size:26pt;\">INTEGRANTE</span></p></body></html>"))
        self.label_10.setText(_translate("BotCore", "<html><head/><body><p align=\"center\"><span style=\" font-size:26pt;\">INTEGRANTE</span></p></body></html>"))

class EquipeWindow(QtWidgets.QMainWindow):
    def __init__(self, id_evento):
        super().__init__()
        self.ui = Ui_BotCore()
        self.ui.setupUi(self)
        self.id_evento = id_evento
        
        self.ui.registrar.clicked.connect(self.registrar_equipe)
        self.ui.cancelar.clicked.connect(self.close)
        
    def gerar_id_equipe(self, nome):
        prefixo = nome[:3].upper().ljust(3, 'X')
        sufixo = ''.join(random.choices(string.ascii_uppercase + string.digits, k=3))
        return prefixo + sufixo
        
    def registrar_equipe(self):
        # Coletar dados
        dados = {
            'nome': self.ui.Nome_Da_Equipe.text().strip(),
            'instituicao': self.ui.instituicao.text().strip(),
            'orientador': self.ui.orientador.text().strip(),
            'capitao': self.ui.capitao.text().strip(),
            'membro2': self.ui.integrante2.text().strip(),
            'membro3': self.ui.integrante3.text().strip(),
            'membro4': self.ui.integrante3_2.text().strip() or None
        }
        
        # Validar campos obrigatórios
        if not all([dados['nome'], dados['instituicao'], dados['capitao'], dados['membro2'], dados['membro3']]):
            QtWidgets.QMessageBox.warning(self, "Aviso", "Preencha todos os campos obrigatórios!")
            return
            
        try:
            db = mdb.connect(
                host="localhost",
                user="root",
                passwd="",
                db="botcore"
            )
            cursor = db.cursor()
            
            # Verificar se equipe já existe
            cursor.execute("SELECT nome_equipe FROM Equipe WHERE nome_equipe = %s", (dados['nome'],))
            if cursor.fetchone():
                QtWidgets.QMessageBox.warning(self, "Erro", "Equipe já cadastrada!")
                return
                
            # Gerar ID
            id_equipe = self.gerar_id_equipe(dados['nome'])
            
            # Inserir no banco
            cursor.execute(
                """INSERT INTO Equipe (
                    ID_equipe, ID_evento, nome_equipe, 
                    instituicao, orientador, capitao, 
                    membro2, membro3, membro4
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                (
                    id_equipe, self.id_evento, dados['nome'],
                    dados['instituicao'], dados['orientador'], dados['capitao'],
                    dados['membro2'], dados['membro3'], dados['membro4']
                )
            )
            db.commit()
            
            QtWidgets.QMessageBox.information(self, "Sucesso", "Equipe registrada com sucesso!")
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