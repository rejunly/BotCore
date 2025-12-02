import mysql.connector
from mysql.connector import Error

def conectar():
    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="botcore"  # Alterado para 'botcore'
        )
        return conexao
    except Error as e:
        print(f"Erro ao conectar ao MySQL: {e}")
        return None

# Funções de Usuário
def fazer_login():
    username = input("Nome de usuário: ")
    senha = input("Senha: ")
    
    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor()
            cursor.execute("SELECT * FROM Usuario WHERE username = %s", (username,))
            usuario = cursor.fetchone()
            
            if usuario:
                if usuario[2] == senha:  # Verifica a senha
                    print("\nLogin realizado com sucesso!")
                    return usuario[0]  # Retorna o ID do usuário
                else:
                    print("\nSenha incorreta!")
            else:
                print("\nNome de usuário não encontrado!")
                
        except Error as e:
            print(f"Erro ao fazer login: {e}")
        finally:
            cursor.close()
            conexao.close()
    return None

def cadastrar_usuario():
    username = input("Crie um nome de usuário: ")
    senha = input("Crie uma senha: ")
    
    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor()
            cursor.execute("INSERT INTO Usuario (username, senha) VALUES (%s, %s)", (username, senha))
            conexao.commit()
            print("\nUsuário cadastrado com sucesso!")
        except Error as e:
            print(f"Erro ao cadastrar usuário: {e}")
        finally:
            cursor.close()
            conexao.close()

# Funções de Eventos e Equipes
def registrar_evento():
    nome = input("Nome do evento: ")
    data = input("Data do evento (YYYY-MM-DD): ")
    
    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor()
            cursor.execute("INSERT INTO Evento (nome_evento, data_evento) VALUES (%s, %s)", (nome, data))
            conexao.commit()
            print(f"\nEvento '{nome}' registrado com sucesso!")
        except Error as e:
            print(f"Erro ao registrar evento: {e}")
        finally:
            cursor.close()
            conexao.close()

def registrar_equipe():
    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor(dictionary=True)
            
            # Selecionar evento
            cursor.execute("SELECT ID_evento, nome_evento FROM Evento")
            eventos = cursor.fetchall()
            print("\nEventos disponíveis:")
            for evento in eventos:
                print(f"{evento['ID_evento']} - {evento['nome_evento']}")
            
            id_evento = int(input("\nDigite o ID do evento: "))
            
            # Dados da equipe
            nome_equipe = input("Nome da equipe: ")
            instituicao = input("Instituição: ")
            orientador = input("Orientador: ")
            
            # Adicionar membros
            print("\nAdicionar membros (3-4 participantes, 1 capitão):")
            membros = []
            for i in range(1, 5):
                nome = input(f"Nome do membro {i} (ou deixe em branco para parar): ")
                if not nome:
                    if i < 4:
                        print("Mínimo de 3 membros!")
                        continue
                    break
                membros.append(nome)
            
            # Definir capitão
            print("\nEscolha o capitão:")
            for idx, membro in enumerate(membros, 1):
                print(f"{idx} - {membro}")
            capitao_idx = int(input("Digite o número do capitão: ")) - 1
            capitao = membros[capitao_idx]
            
            # Preencher membros restantes com valores vazios, se necessário
            while len(membros) < 4:
                membros.append(None)
            
            # Inserir equipe
            cursor.execute("""
                INSERT INTO Equipe 
                (nome_equipe, ID_evento, orientador, instituicao, 
                 membro1, membro2, membro3, membro4, capitao)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (nome_equipe, id_evento, orientador, instituicao, 
                  membros[0], membros[1], membros[2], membros[3], capitao))
            
            conexao.commit()
            print("Equipe registrada com sucesso!")
                
        except Error as e:
            print(f"Erro ao registrar equipe: {e}")
            conexao.rollback()
        finally:
            cursor.close()
            conexao.close()

# Funções de Avaliação e Rankings
def registrar_avaliacao():
    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor(dictionary=True)
            
            # Selecionar equipe
            cursor.execute("SELECT ID_equipe, nome_equipe FROM Equipe")
            equipes = cursor.fetchall()
            print("\nEquipes disponíveis:")
            for equipe in equipes:
                print(f"{equipe['ID_equipe']} - {equipe['nome_equipe']}")
            
            id_equipe = int(input("\nDigite o ID da equipe: "))
            rodada = int(input("Rodada (1-3): "))
            
            print("\nDados da avaliação:")
            # Coletar dados
            tentativa1 = int(input("Ladrilhos 1° tentativa: "))
            tentativa2 = int(input("Ladrilhos 2° tentativa: "))
            tentativa3 = int(input("Ladrilhos 3° tentativa: "))
            
            superar_gangorra = int(input("Superar Gangorra: "))
            superar_intersecao = int(input("Superar Intersecção: "))
            desviar_obstaculo = int(input("Desviar Obstáculo: "))
            subir_rampa = int(input("Subir Rampa: "))
            superar_gap = int(input("Superar Gap: "))
            falha_progresso = int(input("Falhas de Progresso: "))
            
            desafio_surpresa = input("Desafio Surpresa (S/N): ").upper() == 'S'
            minutos = int(input("Minutos percorridos (0-5): "))
            
            vit_verde = int(input("Vítimas área verde: "))
            vit_vermelha = int(input("Vítimas área vermelha: "))
            vit_invertida = int(input("Vítimas área invertida: "))
            
            # Calcular pontuação
            pontos_trajeto = (
                (tentativa1 * 5) + 
                (tentativa2 * 3) + 
                (tentativa3 * 1) +
                (superar_gangorra * 20) +
                (superar_intersecao * 10) +
                (desviar_obstaculo * 20) +
                (subir_rampa * 10) +
                (superar_gap * 10) +
                (60 - (falha_progresso * 5))
            )
            
            multiplicador = 1.0
            if vit_verde > 0: multiplicador *= 1.3
            if vit_vermelha > 0: multiplicador *= 1.3
            if vit_invertida > 0: multiplicador *= 1.1
            if desafio_surpresa: multiplicador *= 1.5
            
            pontuacao_total = int(pontos_trajeto * multiplicador)
            
            # Atualizar pontuação na equipe
            coluna_rodada = f'pontuacao_rodada{rodada}'
            cursor.execute(f"""
                UPDATE Equipe 
                SET {coluna_rodada} = %s 
                WHERE ID_equipe = %s
            """, (pontuacao_total, id_equipe))
            
            conexao.commit()
            print(f"Pontuação total: {pontuacao_total} registrada!")
            
        except Error as e:
            print(f"Erro ao registrar avaliação: {e}")
            conexao.rollback()
        finally:
            cursor.close()
            conexao.close()

def visualizar_rankings():
    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor(dictionary=True)
            
            cursor.execute("""
                SELECT nome_equipe,
                    COALESCE(pontuacao_rodada1, 0) + 
                    COALESCE(pontuacao_rodada2, 0) + 
                    COALESCE(pontuacao_rodada3, 0) AS total
                FROM Equipe
                ORDER BY total DESC
            """)
            
            rankings = cursor.fetchall()
            
            print("\nRanking das Equipes:")
            print("---------------------")
            for idx, equipe in enumerate(rankings, 1):
                print(f"{idx}° Lugar: {equipe['nome_equipe']} - {equipe['total']} pontos")
                
        except Error as e:
            print(f"Erro ao carregar rankings: {e}")
        finally:
            cursor.close()
            conexao.close()

def listar_eventos():
    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor(dictionary=True)
            cursor.execute("SELECT ID_evento, nome_evento, data_evento FROM Evento")
            eventos = cursor.fetchall()
            
            print("\nEventos cadastrados:")
            print("---------------------")
            for evento in eventos:
                print(f"ID: {evento['ID_evento']} | Nome: {evento['nome_evento']} | Data: {evento['data_evento']}")
                
        except Error as e:
            print(f"Erro ao listar eventos: {e}")
        finally:
            cursor.close()
            conexao.close()

def listar_equipes():
    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor(dictionary=True)
            cursor.execute("""
                SELECT e.ID_equipe, e.nome_equipe, e.membro1, e.membro2, 
                       e.membro3, e.membro4, e.capitao, ev.nome_evento 
                FROM Equipe e
                INNER JOIN Evento ev ON e.ID_evento = ev.ID_evento
            """)
            equipes = cursor.fetchall()
            
            print("\nEquipes cadastradas:")
            print("---------------------")
            for equipe in equipes:
                print(f"ID: {equipe['ID_equipe']} | Nome: {equipe['nome_equipe']}")
                print(f"Membros: {equipe['membro1']}, {equipe['membro2']}, {equipe['membro3']}, {equipe['membro4']}")
                print(f"Capitão: {equipe['capitao']} | Evento: {equipe['nome_evento']}")
                print("---------------------")
                
        except Error as e:
            print(f"Erro ao listar equipes: {e}")
        finally:
            cursor.close()
            conexao.close()

def main():
    usuario_logado = None
    
    while True:
        print("\n--- Sistema de Competição ---")
        if not usuario_logado:
            print("1. Fazer Login")
            print("2. Cadastrar Usuário")
        else:
            print("3. Registrar Evento")
            print("4. Registrar Equipe")
            print("5. Registrar Avaliação")
            print("6. Visualizar Rankings")
            print("7. Listar Eventos")
            print("8. Listar Equipes")
            print("9. Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if not usuario_logado:
            if opcao == '1':
                usuario_logado = fazer_login()
            elif opcao == '2':
                cadastrar_usuario()
            else:
                print("Opção inválida!")
        else:
            if opcao == '3':
                registrar_evento()
            elif opcao == '4':
                registrar_equipe()
            elif opcao == '5':
                registrar_avaliacao()
            elif opcao == '6':
                visualizar_rankings()
            elif opcao == '7':
                listar_eventos()
            elif opcao == '8':
                listar_equipes()
            elif opcao == '9':
                print("Saindo...")
                break
            else:
                print("Opção inválida!")