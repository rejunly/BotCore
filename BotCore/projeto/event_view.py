from PyQt5 import QtCore, QtGui, QtWidgets
import MySQLdb as mdb

class Ui_EventoList(object):
    def setupUi(self, EventoList):
        EventoList.setObjectName("EventoList")
        EventoList.resize(1280, 720)
        font = QtGui.QFont()
        font.setFamily("Montserrat")
        font.setPointSize(10)
        EventoList.setFont(font)
        self.centralwidget = QtWidgets.QWidget(EventoList)
        
        # Fundo principal
        self.widget = QtWidgets.QWidget(self.centralwidget)
        self.widget.setGeometry(QtCore.QRect(0, 0, 1280, 720))
        self.widget.setStyleSheet("background-color: rgb(16, 0, 43);")

        # Logo
        self.label_logo = QtWidgets.QLabel(self.widget)
        self.label_logo.setGeometry(QtCore.QRect(560, -19, 161, 161))
        self.label_logo.setPixmap(QtGui.QPixmap(".\projeto\logo.png"))
        self.label_logo.setScaledContents(True)

        # Título
        self.label_titulo = QtWidgets.QLabel(self.widget)
        self.label_titulo.setGeometry(QtCore.QRect(380, 120, 521, 81))
        self.label_titulo.setStyleSheet("""
            color: #ffffff;
            font: 87 36pt "Poppins Black";
            text-align: center;
        """)
        self.label_titulo.setText("<html><head/><body><p align=\"center\">LISTA DE EVENTOS</p></body></html>")

        # Botão SAIR
        self.pushButton_sair = QtWidgets.QPushButton(self.widget)
        self.pushButton_sair.setGeometry(QtCore.QRect(470, 610, 341, 74))
        self.pushButton_sair.setFont(QtGui.QFont("Poppins Black", 25))
        self.pushButton_sair.setStyleSheet("""
            QPushButton {
                background: #bc4749;
                border: 5px solid #bc4749;
                border-radius: 25px;
                color: #FFFFFF;
                font: 87 25pt "Poppins Black";
            }
            QPushButton:hover {
                background-color: transparent;
                color: #bc4749;
            }
        """)
        self.pushButton_sair.setText("SAIR")

        # Barra de pesquisa
        self.lineEdit_pesquisa = QtWidgets.QLineEdit(self.widget)
        self.lineEdit_pesquisa.setGeometry(QtCore.QRect(130, 200, 300, 40))
        self.lineEdit_pesquisa.setPlaceholderText("Pesquisar por nome do evento...")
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

        # Tabela de eventos (Widget principal)
        self.widget_tabela = QtWidgets.QWidget(self.widget)
        self.widget_tabela.setGeometry(QtCore.QRect(130, 249, 1021, 331))
        self.widget_tabela.setStyleSheet("background: white; border-radius: 20px;")

        # Área de rolagem
        self.scrollArea = QtWidgets.QScrollArea(self.widget_tabela)
        self.scrollArea.setGeometry(QtCore.QRect(10, 10, 1001, 300))
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setStyleSheet("background: transparent; border: none;")

        # Tabela
        self.tableWidget = QtWidgets.QTableWidget()
        self.tableWidget.setColumnCount(5)
        self.tableWidget.setHorizontalHeaderLabels(["ID", "NOME DO EVENTO", "EQUIPES", "DATA", "EXCLUIR"])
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
        self.tableWidget.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeToContents)
        self.tableWidget.horizontalHeader().setSectionResizeMode(1, QtWidgets.QHeaderView.Stretch)
        self.tableWidget.horizontalHeader().setSectionResizeMode(2, QtWidgets.QHeaderView.ResizeToContents)
        self.tableWidget.horizontalHeader().setSectionResizeMode(3, QtWidgets.QHeaderView.ResizeToContents)
        self.tableWidget.horizontalHeader().setSectionResizeMode(4, QtWidgets.QHeaderView.ResizeToContents)

        self.scrollArea.setWidget(self.tableWidget)

        EventoList.setCentralWidget(self.centralwidget)
        QtCore.QMetaObject.connectSlotsByName(EventoList)


class EventoListWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_EventoList()
        self.ui.setupUi(self)

        # Conectar botões
        self.ui.pushButton_sair.clicked.connect(self.close)
        self.ui.pushButton_pesquisar.clicked.connect(self.carregar_dados)


        # Carregar dados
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

            pesquisa = self.ui.lineEdit_pesquisa.text().strip()

            query = """
                SELECT ev.ID_evento, ev.nome_evento, ev.data_evento, 
                    (SELECT COUNT(*) FROM Equipe e WHERE e.ID_evento = ev.ID_evento) AS total_equipes
                FROM Evento ev
                WHERE ev.nome_evento LIKE %s
            """
            cursor.execute(query, ('%' + pesquisa + '%',))
            eventos = cursor.fetchall()

            self.ui.tableWidget.setRowCount(len(eventos))

            for row, (id_evento, nome_evento, data_evento, total_equipes) in enumerate(eventos):
                self.ui.tableWidget.setItem(row, 0, QtWidgets.QTableWidgetItem(str(id_evento)))
                self.ui.tableWidget.setItem(row, 1, QtWidgets.QTableWidgetItem(nome_evento))
                self.ui.tableWidget.setItem(row, 2, QtWidgets.QTableWidgetItem(str(total_equipes)))
                self.ui.tableWidget.setItem(row, 3, QtWidgets.QTableWidgetItem(str(data_evento)))

                #   Botão de excluir
                btn_excluir = QtWidgets.QPushButton()
                btn_excluir.setIcon(QtGui.QIcon(".\projeto\lixeira.png"))
                btn_excluir.setIconSize(QtCore.QSize(24, 24))
                btn_excluir.setStyleSheet("background: transparent; border: none;")
                btn_excluir.clicked.connect(lambda _, id=id_evento: self.excluir_evento(id))

                self.ui.tableWidget.setCellWidget(row, 4, btn_excluir)

        except Exception as e:
            QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro ao carregar eventos: {str(e)}')
        finally:
            cursor.close()
            db.close()


    def excluir_evento(self, id_evento):
        reply = QtWidgets.QMessageBox.question(self, 'Excluir Evento',
                                               f'Tem certeza que deseja excluir o evento {id_evento}?',
                                               QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
                                               QtWidgets.QMessageBox.No)

        if reply == QtWidgets.QMessageBox.Yes:
            try:
                db = mdb.connect(host="localhost", user="root", passwd="", db="botcore")
                cursor = db.cursor()
                cursor.execute("DELETE FROM Equipe WHERE ID_Evento = %s", (id_evento,))
                cursor.execute("DELETE FROM Evento WHERE ID_evento = %s", (id_evento,))
                db.commit()

                QtWidgets.QMessageBox.information(self, 'Sucesso', 'Evento excluído com sucesso!')
                self.carregar_dados()

            except Exception as e:
                QtWidgets.QMessageBox.critical(self, 'Erro', f'Erro ao excluir evento: {str(e)}')
            finally:
                cursor.close()
                db.close()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    janela = EventoListWindow()
    janela.show()
    sys.exit(app.exec_())
