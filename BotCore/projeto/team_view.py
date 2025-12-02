from PyQt5 import QtCore, QtGui, QtWidgets
import MySQLdb as mdb

class Ui_EquipeList(object):
    def setupUi(self, EquipeList):
        EquipeList.setObjectName("EquipeList")
        EquipeList.resize(1280, 720)
        font = QtGui.QFont()
        font.setFamily("Montserrat")
        font.setPointSize(10)
        font.setBold(True)
        font.setWeight(75)
        EquipeList.setFont(font)
        self.centralwidget = QtWidgets.QWidget(EquipeList)
        self.centralwidget.setObjectName("centralwidget")
        
        # Widget principal com fundo roxo
        self.widget = QtWidgets.QWidget(self.centralwidget)
        self.widget.setGeometry(QtCore.QRect(0, 0, 1280, 720))
        self.widget.setStyleSheet("background-color: rgb(16, 0, 43);")
        
        # Logo
        self.label_2 = QtWidgets.QLabel(self.widget)
        self.label_2.setGeometry(QtCore.QRect(560, -19, 161, 161))  # Ajustado para ficar acima do título
        self.label_2.setPixmap(QtGui.QPixmap(".\projeto\logo.png"))
        self.label_2.setScaledContents(True)

        # Botão SAIR
        self.pushButton_sair = QtWidgets.QPushButton(self.widget)
        self.pushButton_sair.setGeometry(QtCore.QRect(470, 610, 341, 74))
        font = QtGui.QFont()
        font.setFamily("Poppins Black")
        font.setPointSize(25)
        self.pushButton_sair.setFont(font)
        self.pushButton_sair.setStyleSheet("""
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
        
        # Título LISTA DE EQUIPES
        self.label_titulo = QtWidgets.QLabel(self.widget)
        self.label_titulo.setGeometry(QtCore.QRect(380, 120, 521, 81))  # Ajustado para ficar abaixo da logo
        self.label_titulo.setStyleSheet("""
            color: #ffffff;
            font: 87 36pt "Poppins Black";
            min-height: 40px;
            padding: 12px 14px;
            text-align: center;
        """)
        
        # Widget que contém a tabela (com bordas arredondadas)
        self.widget_tabela = QtWidgets.QWidget(self.widget)
        self.widget_tabela.setGeometry(QtCore.QRect(130, 249, 1021, 331))
        self.widget_tabela.setStyleSheet("""
            background: white;
            border-radius: 20px;
        """)
        
        # Área de rolagem para a tabela
        self.scrollArea = QtWidgets.QScrollArea(self.widget_tabela)
        self.scrollArea.setGeometry(QtCore.QRect(10, 10, 1001, 300))
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setStyleSheet("background: transparent; border: none;")
        
        # Tabela de equipes
        self.tableWidget = QtWidgets.QTableWidget()
        self.tableWidget.setColumnCount(5)
        self.tableWidget.setHorizontalHeaderLabels(["NOME DA EQUIPE", "EVENTO", "INSTITUIÇÃO", "INTEGRANTES", "REMOVER"])
        self.tableWidget.setRowCount(0)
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
                font-size: 18px;
                font-weight: bold;
                padding: 10px;
            }
        """)
        self.tableWidget.setStyleSheet("""
            QTableWidget {
                font-family: Poppins;
                font-size: 16px;
                color: #10002B;
                border-radius: 20px;
            }
        """)
        
        # Ajustar largura das colunas
        self.tableWidget.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.Stretch)
        self.tableWidget.horizontalHeader().setSectionResizeMode(1, QtWidgets.QHeaderView.ResizeToContents)
        self.tableWidget.horizontalHeader().setSectionResizeMode(2, QtWidgets.QHeaderView.ResizeToContents)
        self.tableWidget.horizontalHeader().setSectionResizeMode(3, QtWidgets.QHeaderView.ResizeToContents)
        self.tableWidget.horizontalHeader().setSectionResizeMode(4, QtWidgets.QHeaderView.ResizeToContents)
        
        self.scrollArea.setWidget(self.tableWidget)
        
        # Barra de pesquisa
        self.lineEdit_pesquisa = QtWidgets.QLineEdit(self.widget)
        self.lineEdit_pesquisa.setGeometry(QtCore.QRect(130, 200, 300, 40))
        self.lineEdit_pesquisa.setPlaceholderText("Pesquisar por nome da equipe...")
        self.lineEdit_pesquisa.setStyleSheet("""
            QLineEdit {
                background: white;
                border-radius: 10px;
                padding: 5px;
                font-family: Poppins;
                font-size: 14px;
            }
        """)
        
        # Botão de pesquisa
        self.pushButton_pesquisar = QtWidgets.QPushButton(self.widget)
        self.pushButton_pesquisar.setGeometry(QtCore.QRect(440, 200, 100, 40))
        self.pushButton_pesquisar.setText("Pesquisar")
        self.pushButton_pesquisar.setStyleSheet("""
            QPushButton {
                background: #bc4749;
                border-radius: 10px;
                color: white;
                font-family: Poppins;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #a63c3e;
            }
        """)
        
        # Filtro por evento
        self.comboBox_evento = QtWidgets.QComboBox(self.widget)
        self.comboBox_evento.setGeometry(QtCore.QRect(560, 200, 300, 40))
        self.comboBox_evento.setStyleSheet("""
            QComboBox {
                background: white;
                border-radius: 10px;
                padding: 5px;
                font-family: Poppins;
                font-size: 14px;
            }
        """)
        self.comboBox_evento.addItem("Todos os Eventos")
        
        # Botão de atualizar
        self.pushButton_atualizar = QtWidgets.QPushButton(self.widget)
        self.pushButton_atualizar.setGeometry(QtCore.QRect(880, 200, 100, 40))
        self.pushButton_atualizar.setText("Filtrar")
        self.pushButton_atualizar.setStyleSheet("""
            QPushButton {
                background: #bc4749;
                border-radius: 10px;
                color: white;
                font-family: Poppins;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #a63c3e;
            }
        """)
        
        EquipeList.setCentralWidget(self.centralwidget)

        self.retranslateUi(EquipeList)
        QtCore.QMetaObject.connectSlotsByName(EquipeList)

    def retranslateUi(self, EquipeList):
        _translate = QtCore.QCoreApplication.translate
        EquipeList.setWindowTitle(_translate("EquipeList", "Lista de Equipes"))
        self.pushButton_sair.setText(_translate("EquipeList", "SAIR"))
        self.label_titulo.setText(_translate("EquipeList", "<html><head/><body><p align=\"center\">LISTA DE EQUIPES</p></body></html>"))


class EquipeListWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_EquipeList()
        self.ui.setupUi(self)
        
        # Conectar botões
        self.ui.pushButton_sair.clicked.connect(self.close)
        self.ui.pushButton_atualizar.clicked.connect(self.carregar_dados)
        self.ui.pushButton_pesquisar.clicked.connect(self.carregar_dados)  # Botão de pesquisa
        
        # Carregar eventos no combobox
        self.carregar_eventos()
        # Carregar dados iniciais
        self.carregar_dados()

    def carregar_eventos(self):
        try:
            db = mdb.connect(
                host="localhost",
                user="root",
                passwd="",
                db="botcore"
            )
            cursor = db.cursor()
            cursor.execute("SELECT nome_evento FROM Evento")
            eventos = cursor.fetchall()
            
            for evento in eventos:
                self.ui.comboBox_evento.addItem(evento[0])
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro ao carregar eventos: {str(e)}')
        finally:
            cursor.close()
            db.close()

    def carregar_dados(self):
        try:
            db = mdb.connect(
                host="localhost",
                user="root",
                passwd="",
                db="botcore"
            )
            cursor = db.cursor()
            
            # Filtros
            pesquisa = self.ui.lineEdit_pesquisa.text().strip()
            evento = self.ui.comboBox_evento.currentText()
            
            query = """
                SELECT e.nome_equipe, ev.nome_evento, e.instituicao,
                       (CASE WHEN e.membro4 IS NOT NULL THEN 4 ELSE 3 END) AS integrantes
                FROM Equipe e
                JOIN Evento ev ON e.ID_evento = ev.ID_evento
                WHERE (%s = 'Todos os Eventos' OR ev.nome_evento = %s)
                AND (e.nome_equipe LIKE %s)
            """
            cursor.execute(query, (evento, evento, f"%{pesquisa}%"))
            equipes = cursor.fetchall()
            
            self.ui.tableWidget.setRowCount(len(equipes))
            
            for row, (nome, evento, instituicao, integrantes) in enumerate(equipes):
                # Nome da equipe
                item_nome = QtWidgets.QTableWidgetItem(nome)
                item_nome.setFont(QtGui.QFont("Poppins", 14))
                
                # Evento
                item_evento = QtWidgets.QTableWidgetItem(evento)
                
                # Instituição
                item_instituicao = QtWidgets.QTableWidgetItem(instituicao)
                
                # Integrantes
                item_integrantes = QtWidgets.QTableWidgetItem(str(integrantes))
                item_integrantes.setTextAlignment(QtCore.Qt.AlignCenter)
                
                # Botão de remover (ícone de lixeira)
                btn_remover = QtWidgets.QPushButton()
                btn_remover.setIcon(QtGui.QIcon(".\projeto\lixeira.png"))
                btn_remover.setIconSize(QtCore.QSize(24, 24))
                btn_remover.setStyleSheet("""
                    QPushButton {
                        background: transparent;
                        border: none;
                    }
                    QPushButton:hover {
                        opacity: 0.7;
                    }
                """)
                btn_remover.clicked.connect(lambda _, n=nome: self.remover_equipe(n))
                
                self.ui.tableWidget.setItem(row, 0, item_nome)
                self.ui.tableWidget.setItem(row, 1, item_evento)
                self.ui.tableWidget.setItem(row, 2, item_instituicao)
                self.ui.tableWidget.setItem(row, 3, item_integrantes)
                self.ui.tableWidget.setCellWidget(row, 4, btn_remover)
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro ao carregar dados: {str(e)}')
        finally:
            cursor.close()
            db.close()

    def remover_equipe(self, nome_equipe):
        try:
            db = mdb.connect(
                host="localhost",
                user="root",
                passwd="",
                db="botcore"
            )
            cursor = db.cursor()
            
            cursor.execute("DELETE FROM Equipe WHERE nome_equipe = %s", (nome_equipe,))
            db.commit()
            
            QtWidgets.QMessageBox.information(self, 'Sucesso', 'Equipe removida com sucesso!')
            self.carregar_dados()  # Atualizar a tabela
            
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro ao remover equipe: {str(e)}')
        finally:
            cursor.close()
            db.close()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    janela = EquipeListWindow()
    janela.show()
    sys.exit(app.exec_())