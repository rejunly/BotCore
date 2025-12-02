from PyQt5 import QtCore, QtGui, QtWidgets
import MySQLdb as mdb
import random


class Ui_BotCore(object):
    def setupUi(self, BotCore):
        BotCore.setObjectName("BotCore")
        BotCore.resize(1280, 720)
        BotCore.setFixedSize(1280, 720)  # Impede redimensionamento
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
        self.registrar = QtWidgets.QPushButton(self.widget)
        self.registrar.setGeometry(QtCore.QRect(490, 640, 301, 71))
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
        self.cancelar.setGeometry(QtCore.QRect(830, 640, 301, 71))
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
        self.label.setGeometry(QtCore.QRect(330, -20, 621, 121))
        self.label.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"")
        self.label.setObjectName("label")
        self.label_4 = QtWidgets.QLabel(self.widget)
        self.label_4.setGeometry(QtCore.QRect(0, 80, 1281, 51))
        self.label_4.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_4.setObjectName("label_4")
        self.label_5 = QtWidgets.QLabel(self.widget)
        self.label_5.setGeometry(QtCore.QRect(50, 150, 241, 51))
        self.label_5.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_5.setObjectName("label_5")
        self.label_6 = QtWidgets.QLabel(self.widget)
        self.label_6.setGeometry(QtCore.QRect(420, 150, 291, 51))
        self.label_6.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_6.setObjectName("label_6")
        self.label_7 = QtWidgets.QLabel(self.widget)
        self.label_7.setGeometry(QtCore.QRect(850, 150, 311, 51))
        self.label_7.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_7.setObjectName("label_7")
        self.label_8 = QtWidgets.QLabel(self.widget)
        self.label_8.setGeometry(QtCore.QRect(0, 220, 1281, 51))
        self.label_8.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_8.setObjectName("label_8")
        self.label_9 = QtWidgets.QLabel(self.widget)
        self.label_9.setGeometry(QtCore.QRect(0, 470, 1281, 51))
        self.label_9.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_9.setObjectName("label_9")
        self.label_10 = QtWidgets.QLabel(self.widget)
        self.label_10.setGeometry(QtCore.QRect(50, 550, 521, 51))
        self.label_10.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_10.setObjectName("label_10")
        self.label_11 = QtWidgets.QLabel(self.widget)
        self.label_11.setGeometry(QtCore.QRect(710, 550, 441, 51))
        self.label_11.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_11.setObjectName("label_11")
        self.label_12 = QtWidgets.QLabel(self.widget)
        self.label_12.setGeometry(QtCore.QRect(90, 290, 381, 41))
        self.label_12.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_12.setObjectName("label_12")
        self.label_13 = QtWidgets.QLabel(self.widget)
        self.label_13.setGeometry(QtCore.QRect(90, 350, 381, 41))
        self.label_13.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_13.setObjectName("label_13")
        self.label_14 = QtWidgets.QLabel(self.widget)
        self.label_14.setGeometry(QtCore.QRect(90, 410, 381, 41))
        self.label_14.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_14.setObjectName("label_14")
        self.label_15 = QtWidgets.QLabel(self.widget)
        self.label_15.setGeometry(QtCore.QRect(510, 290, 381, 41))
        self.label_15.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_15.setObjectName("label_15")
        self.label_16 = QtWidgets.QLabel(self.widget)
        self.label_16.setGeometry(QtCore.QRect(510, 350, 381, 41))
        self.label_16.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_16.setObjectName("label_16")
        self.label_17 = QtWidgets.QLabel(self.widget)
        self.label_17.setGeometry(QtCore.QRect(510, 410, 381, 41))
        self.label_17.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_17.setObjectName("label_17")
        self.superar_gaps = QtWidgets.QSpinBox(self.widget)
        self.superar_gaps.setGeometry(QtCore.QRect(10, 290, 61, 41))
        self.superar_gaps.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.superar_gaps.setObjectName("superar_gaps")
        self.superar_inter = QtWidgets.QSpinBox(self.widget)
        self.superar_inter.setGeometry(QtCore.QRect(10, 350, 61, 41))
        self.superar_inter.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.superar_inter.setObjectName("superar_inter")
        self.superar_lombada = QtWidgets.QSpinBox(self.widget)
        self.superar_lombada.setGeometry(QtCore.QRect(10, 410, 61, 41))
        self.superar_lombada.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.superar_lombada.setObjectName("superar_lombada")
        self.superar_rampa = QtWidgets.QSpinBox(self.widget)
        self.superar_rampa.setGeometry(QtCore.QRect(430, 290, 61, 41))
        self.superar_rampa.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.superar_rampa.setObjectName("superar_rampa")
        self.superar_gangorra = QtWidgets.QSpinBox(self.widget)
        self.superar_gangorra.setGeometry(QtCore.QRect(430, 350, 61, 41))
        self.superar_gangorra.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.superar_gangorra.setObjectName("superar_gangorra")
        self.desviar = QtWidgets.QSpinBox(self.widget)
        self.desviar.setGeometry(QtCore.QRect(430, 410, 61, 41))
        self.desviar.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.desviar.setObjectName("desviar")
        self.label_18 = QtWidgets.QLabel(self.widget)
        self.label_18.setGeometry(QtCore.QRect(970, 290, 381, 41))
        self.label_18.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_18.setObjectName("label_18")
        self.final_2 = QtWidgets.QSpinBox(self.widget)
        self.final_2.setGeometry(QtCore.QRect(890, 290, 61, 41))
        self.final_2.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.final_2.setObjectName("final_2")
        self.desafio_surpresa = QtWidgets.QSpinBox(self.widget)
        self.desafio_surpresa.setGeometry(QtCore.QRect(890, 350, 61, 41))
        self.desafio_surpresa.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.desafio_surpresa.setObjectName("desafio_surpresa")
        self.label_19 = QtWidgets.QLabel(self.widget)
        self.label_19.setGeometry(QtCore.QRect(970, 350, 381, 41))
        self.label_19.setStyleSheet("color: #ffffff;\n"
"font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_19.setObjectName("label_19")
        self.falha_progresso = QtWidgets.QSpinBox(self.widget)
        self.falha_progresso.setGeometry(QtCore.QRect(890, 410, 61, 41))
        self.falha_progresso.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.falha_progresso.setObjectName("falha_progresso")
        self.label_20 = QtWidgets.QLabel(self.widget)
        self.label_20.setGeometry(QtCore.QRect(970, 410, 381, 41))
        self.label_20.setStyleSheet("color: #ffffff;\n"
"font: 87 36pt \"Poppins Black\";\n"
"text-align: center;")
        self.label_20.setObjectName("label_20")
        self.Nome_Da_Equipe_6 = QtWidgets.QLineEdit(self.widget)
        self.Nome_Da_Equipe_6.setGeometry(QtCore.QRect(150, 640, 301, 71))
        self.Nome_Da_Equipe_6.setStyleSheet("background: rgb(16, 0, 43);\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 25px;\n"
"    color: #FFFFFF;\n"
"    font: 87 25pt \"Poppins Black\";\n"
"    padding: 12px 14px;\n"
"    text-align: center;")
        self.Nome_Da_Equipe_6.setObjectName("Nome_Da_Equipe_6")
        self.vitima_correta = QtWidgets.QSpinBox(self.widget)
        self.vitima_correta.setGeometry(QtCore.QRect(590, 550, 81, 51))
        self.vitima_correta.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.vitima_correta.setObjectName("vitima_correta")
        self.vitima_invertida = QtWidgets.QSpinBox(self.widget)
        self.vitima_invertida.setGeometry(QtCore.QRect(1140, 550, 81, 51))
        self.vitima_invertida.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.vitima_invertida.setObjectName("vitima_invertida")
        self.tentativa_1 = QtWidgets.QSpinBox(self.widget)
        self.tentativa_1.setGeometry(QtCore.QRect(310, 150, 81, 51))
        self.tentativa_1.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.tentativa_1.setObjectName("tentativa_1")
        self.tentativa_2 = QtWidgets.QSpinBox(self.widget)
        self.tentativa_2.setGeometry(QtCore.QRect(730, 150, 81, 51))
        self.tentativa_2.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.tentativa_2.setObjectName("tentativa_2")
        self.tentativa_3 = QtWidgets.QSpinBox(self.widget)
        self.tentativa_3.setGeometry(QtCore.QRect(1160, 150, 81, 51))
        self.tentativa_3.setStyleSheet("background: #FFFFFF;\n"
"    border: 5px solid #FFFFFF;\n"
"    border-radius: 15px;\n"
"    color: rgb(16, 0, 43);\n"
"    font: 87 20pt \"Poppins Black\";\n"
"text-align: center;")
        self.tentativa_3.setObjectName("tentativa_3")
        BotCore.setCentralWidget(self.centralwidget)

        self.retranslateUi(BotCore)
        QtCore.QMetaObject.connectSlotsByName(BotCore)

    def retranslateUi(self, BotCore):
        _translate = QtCore.QCoreApplication.translate
        BotCore.setWindowTitle(_translate("BotCore", "BotCore"))
        self.registrar.setText(_translate("BotCore", "REGISTRAR"))
        self.cancelar.setText(_translate("BotCore", "CANCELAR"))
        self.label.setText(_translate("BotCore", "<html><head/><body><p align=\"center\">AVALIAÇÃO DA RODADA</p></body></html>"))
        self.label_4.setText(_translate("BotCore", "<html><head/><body><p align=\"center\"><span style=\" font-size:26pt; font-style:italic;\">― LADRILHOS CONCLUÍDOS ―</span></p></body></html>"))
        self.label_5.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:26pt;\">1ª TENTATIVA</span></p></body></html>"))
        self.label_6.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:26pt;\">|ㅤ2ª TENTATIVA</span></p></body></html>"))
        self.label_7.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:26pt;\">|ㅤ3ª TENTATIVA</span></p></body></html>"))
        self.label_8.setText(_translate("BotCore", "<html><head/><body><p align=\"center\"><span style=\" font-size:26pt; font-style:italic;\">― DESAFIOS CONCLUÍDOS ―</span></p></body></html>"))
        self.label_9.setText(_translate("BotCore", "<html><head/><body><p align=\"center\"><span style=\" font-size:26pt; font-style:italic;\">― ÁREA DE RESGATE ―</span></p></body></html>"))
        self.label_10.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:28pt;\">VÍTIMAS NA ÁREA CORRETA</span></p></body></html>"))
        self.label_11.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:26pt;\">|ㅤVÍTIMAS INVERTIDAS</span></p></body></html>"))
        self.label_12.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:20pt;\">SUPERAR GAPS</span></p></body></html>"))
        self.label_13.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:20pt;\">SUPERAR INTERSEÇÃO</span></p></body></html>"))
        self.label_14.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:20pt;\">SUPERAR LOMBADAS</span></p></body></html>"))
        self.label_15.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:20pt;\">SUPERAR UMA RAMPA</span></p></body></html>"))
        self.label_16.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:20pt;\">SUPERAR GANGORRA</span></p></body></html>"))
        self.label_17.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:20pt;\">DESVIAR DE OBSTÁCULO</span></p></body></html>"))
        self.label_18.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:20pt;\">LADRILHO FINAL</span></p></body></html>"))
        self.label_19.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:20pt;\">DESAFIO SURPRESA</span></p></body></html>"))
        self.label_20.setText(_translate("BotCore", "<html><head/><body><p><span style=\" font-size:20pt;\">FALHA DE PROGRESSO</span></p></body></html>"))
        self.Nome_Da_Equipe_6.setWhatsThis(_translate("BotCore", "<html><head/><body><p align=\"center\">10</p></body></html>"))
        self.Nome_Da_Equipe_6.setText(_translate("BotCore", "TEMPO: "))

class EvaluationWindow(QtWidgets.QMainWindow):
    def __init__(self, team_id, rodada, parent=None):
        super().__init__(parent)  # Correto: chama o construtor de QMainWindow
        self.ui = Ui_BotCore()
        self.ui.setupUi(self)

        # Armazena os parâmetros na instância
        self.team_id = team_id  
        self.rodada = rodada  

        
        # Configurar campos
        self.setup_ui()
        self.load_team_data()
        
        # Conectar botões
        self.ui.registrar.clicked.connect(self.salvar_avaliacao)
        self.ui.cancelar.clicked.connect(self.close)

    def setup_ui(self):
        # Configurar validador de tempo
        self.ui.Nome_Da_Equipe_6.setText("TEMPO: ")
        self.ui.Nome_Da_Equipe_6.textChanged.connect(self.validar_tempo)
        
        # Substituir spin box por checkbox para desafio surpresa
        self.desafio_checkbox = QtWidgets.QCheckBox(self.ui.widget)
        self.desafio_checkbox.setGeometry(QtCore.QRect(890, 350, 61, 41))
        self.ui.label_19.setText("DESAFIO SURPRESA (1.5x)")

    def validar_tempo(self):
        texto = self.ui.Nome_Da_Equipe_6.text()
        if not texto.startswith("TEMPO: "):
            self.ui.Nome_Da_Equipe_6.setText("TEMPO: ")
        else:
            try:
                int(texto[7:])
            except:
                self.ui.Nome_Da_Equipe_6.setText("TEMPO: ")

    def load_team_data(self):
        try:
            db = mdb.connect(
                host="localhost",
                user="root",
                passwd="",
                db="botcore"
            )
            cursor = db.cursor()
            cursor.execute("SELECT nome_equipe FROM Equipe WHERE ID_equipe = %s", (self.team_id,))
            self.team_name = cursor.fetchone()[0]
            
            # Gerar ID da avaliação
            prefixo = self.team_name[:3].upper().ljust(3, 'X')
            self.id_avaliacao = f"{prefixo}ROD{self.rodada}"
            
        except mdb.Error as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro ao carregar dados: {str(e)}')
        finally:
            if 'cursor' in locals(): cursor.close()
            if 'db' in locals(): db.close()

    def calcular_pontuacao(self):
        try:
            # Coletar valores
            t1 = self.ui.tentativa_1.value()
            t2 = self.ui.tentativa_2.value()
            t3 = self.ui.tentativa_3.value()
            
            desafios = {
                'gangorra': self.ui.superar_gangorra.value(),
                'intersecao': self.ui.superar_inter.value(),
                'obstaculo': self.ui.desviar.value(),
                'rampa': self.ui.superar_rampa.value(),
                'gap': self.ui.superar_gaps.value(),
                'falha': self.ui.falha_progresso.value()
            }
            
            tempo = int(self.ui.Nome_Da_Equipe_6.text()[7:]) if self.ui.Nome_Da_Equipe_6.text()[7:] else 0
            vitimas = {
                'certas': self.ui.vitima_correta.value(),
                'invertidas': self.ui.vitima_invertida.value()
            }
            desafio_surpresa = self.desafio_checkbox.isChecked()

            # Cálculos
            pontos_ladrilhos = (t1 * 5) + (t2 * 3) + (t3 * 1)
            pontos_desafios = (
                desafios['gangorra'] * 20 +
                desafios['intersecao'] * 10 +
                desafios['obstaculo'] * 20 +
                desafios['rampa'] * 10 +
                desafios['gap'] * 10
            )
            chegada = max(60 - (5 * desafios['falha']), 0)
            
            multiplicadores = 1.0
            if vitimas['certas'] > 0:
                multiplicadores *= (1.3 ** vitimas['certas'])
            if vitimas['invertidas'] > 0:
                multiplicadores *= (1.1 ** vitimas['invertidas'])
            if desafio_surpresa:
                multiplicadores *= 1.5

            total = int((pontos_ladrilhos + pontos_desafios + chegada) * multiplicadores)
            return total
            
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro nos cálculos: {str(e)}')
            return None

    def salvar_avaliacao(self):
        pontuacao_total = self.calcular_pontuacao()
        if pontuacao_total is None:
            return

        try:
            db = mdb.connect(
                host="localhost",
                user="root",
                passwd="",
                db="botcore"
            )
            cursor = db.cursor()

            # Inserir avaliação
            cursor.execute("""
                INSERT INTO Avaliacao (
                    ID_avaliacao, ID_equipe, rodada, tentativa1, tentativa2, tentativa3,
                    superar_gangorra, superar_intersecao, desviar_obstaculo, subir_rampa,
                    superar_gap, falha_progresso, desafio_surpresa, minutos_percorridos,
                    vitimas_certas, vitimas_invertidas, ladrilho_chegada
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                self.id_avaliacao, self.team_id, self.rodada,
                self.ui.tentativa_1.value(), self.ui.tentativa_2.value(), self.ui.tentativa_3.value(),
                self.ui.superar_gangorra.value(), self.ui.superar_inter.value(), self.ui.desviar.value(),
                self.ui.superar_rampa.value(), self.ui.superar_gaps.value(), self.ui.falha_progresso.value(),
                self.desafio_checkbox.isChecked(),
                int(self.ui.Nome_Da_Equipe_6.text()[7:]) if self.ui.Nome_Da_Equipe_6.text()[7:] else 0,
                self.ui.vitima_correta.value(), self.ui.vitima_invertida.value(),
                max(60 - (5 * self.ui.falha_progresso.value()), 0)
            ))

            # Atualizar pontuação da equipe
            coluna = f"pontuacao_rodada{self.rodada}"
            cursor.execute(f"""
                UPDATE Equipe 
                SET {coluna} = %s 
                WHERE ID_equipe = %s
            """, (pontuacao_total, self.team_id))

            db.commit()
            QtWidgets.QMessageBox.information(self, 'Sucesso', 'Avaliação registrada!')
            self.close()

        except mdb.Error as e:
            db.rollback()
            QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro no banco: {str(e)}')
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