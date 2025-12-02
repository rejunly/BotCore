from PyQt5 import QtCore, QtGui, QtWidgets
import MySQLdb as mdb

class Ui_BotCore(object):
    def setupUi(self, BotCore):
        BotCore.setObjectName("BotCore")
        BotCore.resize(1280, 720)
        BotCore.setFixedSize(1280, 718)  # Impede redimensionamento
        font = QtGui.QFont()
        font.setFamily("Montserrat")
        font.setPointSize(10)
        font.setBold(True)
        font.setWeight(75)
        BotCore.setFont(font)
        self.centralwidget = QtWidgets.QWidget(BotCore)
        self.centralwidget.setObjectName("centralwidget")
        
        # Widget principal com fundo roxo
        self.widget = QtWidgets.QWidget(self.centralwidget)
        self.widget.setGeometry(QtCore.QRect(0, 0, 1280, 720))
        self.widget.setStyleSheet("background-color: rgb(16, 0, 43);")
        
        # Logo
        self.label_2 = QtWidgets.QLabel(self.widget)
        self.label_2.setGeometry(QtCore.QRect(560, 0, 161, 161))
        self.label_2.setPixmap(QtGui.QPixmap(".\projeto\logo.png"))
        self.label_2.setScaledContents(True)
        
        # Botão SAIR
        self.pushButton_10 = QtWidgets.QPushButton(self.widget)
        self.pushButton_10.setGeometry(QtCore.QRect(470, 610, 341, 74))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(25)
        self.pushButton_10.setFont(font)
        self.pushButton_10.setStyleSheet("""
            QPushButton {
                background: #bc4749;
                border: 5px solid #bc4749;
                border-radius: 25px;
                color: #FFFFFF;
                font: 87 25pt "Poppins Black";
                padding: 12px 14px;
            }
            QPushButton:hover {
                background-color: transparent;
                color: #bc4749;
            }
            QPushButton:pressed {
                opacity: 0.5;
            }
        """)
        
        # Título RANKING
        self.label = QtWidgets.QLabel(self.widget)
        self.label.setGeometry(QtCore.QRect(380, 140, 521, 131))
        self.label.setStyleSheet("""
            color: #ffffff;
            font: 87 36pt "Poppins Black";
            min-height: 40px;
            padding: 12px 14px;
            text-align: center;
        """)
        
        # Widget que contém a tabela (com bordas arredondadas)
        self.widget_2 = QtWidgets.QWidget(self.widget)
        self.widget_2.setGeometry(QtCore.QRect(130, 249, 1021, 331))  # Ajustado para não sobrepor o botão
        self.widget_2.setStyleSheet("""
            background: white;
            border-radius: 20px;
        """)
        
        # Área de rolagem para o ranking
        self.scrollArea = QtWidgets.QScrollArea(self.widget_2)
        self.scrollArea.setGeometry(QtCore.QRect(10, 10, 1001, 300))  # Margem interna
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setStyleSheet("background: transparent; border: none;")
        
        # Tabela de ranking
        self.tableWidget = QtWidgets.QTableWidget()
        self.tableWidget.setColumnCount(3)
        self.tableWidget.setHorizontalHeaderLabels(["COLOCAÇÃO", "NOME DA EQUIPE", "PONTUAÇÃO"])
        self.tableWidget.setRowCount(20)
        self.tableWidget.verticalHeader().setVisible(False)
        self.tableWidget.setEditTriggers(QtWidgets.QTableWidget.NoEditTriggers)
        self.tableWidget.setSelectionMode(QtWidgets.QTableWidget.NoSelection)
        self.tableWidget.setShowGrid(False)
        
        # Estilização da tabela
        self.tableWidget.horizontalHeader().setStyleSheet("""
            QHeaderView::section {
                background-color: white;
                color: #10002B;
                font-family: Poppins;
                font-size: 20px;  /* Aumentei o tamanho da fonte */
                font-weight: bold;
                padding: 10px;
            }
        """)
        self.tableWidget.setStyleSheet("""
            QTableWidget {
                font-family: Poppins;
                font-size: 20px;  /* Aumentei o tamanho da fonte */
                color: #10002B;
                border-radius: 20px;
            }
        """)
        
        self.tableWidget.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeToContents)
        self.tableWidget.horizontalHeader().setSectionResizeMode(1, QtWidgets.QHeaderView.Stretch)
        self.tableWidget.horizontalHeader().setSectionResizeMode(2, QtWidgets.QHeaderView.ResizeToContents)
        
        self.scrollArea.setWidget(self.tableWidget)
        BotCore.setCentralWidget(self.centralwidget)

        self.retranslateUi(BotCore)
        QtCore.QMetaObject.connectSlotsByName(BotCore)
        
        # Ajustar largura das colunas
        self.tableWidget.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeToContents)
        self.tableWidget.horizontalHeader().setSectionResizeMode(1, QtWidgets.QHeaderView.Stretch)
        self.tableWidget.horizontalHeader().setSectionResizeMode(2, QtWidgets.QHeaderView.ResizeToContents)
        
        self.scrollArea.setWidget(self.tableWidget)
        BotCore.setCentralWidget(self.centralwidget)

        self.retranslateUi(BotCore)
        QtCore.QMetaObject.connectSlotsByName(BotCore)

    def retranslateUi(self, BotCore):
        _translate = QtCore.QCoreApplication.translate
        BotCore.setWindowTitle(_translate("BotCore", "BotCore"))
        self.pushButton_10.setText(_translate("BotCore", "SAIR"))
        self.label.setText(_translate("BotCore", "<html><head/><body><p align=\"center\">RANKING</p></body></html>"))

class RankingWindow(QtWidgets.QMainWindow):
    def __init__(self, event_id):
        super().__init__()
        self.ui = Ui_BotCore()
        self.ui.setupUi(self)
        self.event_id = event_id
        self.ui.pushButton_10.clicked.connect(self.close)
        self.carregar_dados()

    def carregar_dados(self):
        try:
            db = mdb.connect(
                host="localhost",
                user="root",
                passwd="",
                db="botcore"
            )
            cursor = db.cursor()
            
            cursor.execute("""
                SELECT nome_equipe, 
                    COALESCE(pontuacao_rodada1, 0) + 
                    COALESCE(pontuacao_rodada2, 0) + 
                    COALESCE(pontuacao_rodada3, 0) AS total
                FROM Equipe
                WHERE ID_evento = %s
                ORDER BY total DESC
            """, (self.event_id,))
            
            equipes = cursor.fetchall()
            
            self.ui.tableWidget.setRowCount(len(equipes))
            
            for row, (nome, total) in enumerate(equipes):
                # Colocação
                item_coloc = QtWidgets.QTableWidgetItem(str(row+1))
                item_coloc.setTextAlignment(QtCore.Qt.AlignCenter)
                
                # Nome
                item_nome = QtWidgets.QTableWidgetItem(nome.upper())
                item_nome.setFont(QtGui.QFont("Poppins", 16))
                
                # Pontuação
                item_pontos = QtWidgets.QTableWidgetItem(str(total))
                item_pontos.setTextAlignment(QtCore.Qt.AlignCenter)
                
                self.ui.tableWidget.setItem(row, 0, item_coloc)
                self.ui.tableWidget.setItem(row, 1, item_nome)
                self.ui.tableWidget.setItem(row, 2, item_pontos)
                
                # Cores para top 3
                if row < 3:
                    cores = ["#cca43b", "#889696", "#aa6c2a"]
                    for col in range(3):
                        self.ui.tableWidget.item(row, col).setBackground(QtGui.QColor(cores[row]))
            
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro ao carregar dados: {str(e)}')
        finally:
            cursor.close()
            db.close()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    janela = RankingWindow("TESTE")  # Para testes
    janela.show()
    sys.exit(app.exec_())