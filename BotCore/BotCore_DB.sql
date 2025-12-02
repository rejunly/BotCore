CREATE DATABASE IF NOT EXISTS botcore;
USE botcore;

-- Tabela de Usuários
CREATE TABLE Usuario (
    ID_user INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(255) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL
);

-- Tabela de Eventos
CREATE TABLE Evento (
    ID_evento VARCHAR(6) NOT NULL PRIMARY KEY,
    nome_evento VARCHAR(255) NOT NULL,
    data_evento DATE NOT NULL
);

-- Tabela de Equipes
CREATE TABLE Equipe (
    ID_equipe VARCHAR(6) NOT NULL PRIMARY KEY,
    ID_evento VARCHAR(6) NOT NULL,
    nome_equipe VARCHAR(255) NOT NULL,
    orientador VARCHAR(255),
    instituicao VARCHAR(255) NOT NULL,
    capitao VARCHAR(255) NOT NULL,  -- Nome do capitão
    membro2 VARCHAR(255) NOT NULL,  -- Nome do segundo membro
    membro3 VARCHAR(255) NOT NULL,  -- Nome do terceiro membro
    membro4 VARCHAR(255),           -- Nome do quarto membro (opcional)
    pontuacao_rodada1 INT DEFAULT NULL,
    pontuacao_rodada2 INT DEFAULT NULL,
    pontuacao_rodada3 INT DEFAULT NULL,
    FOREIGN KEY (ID_evento) REFERENCES Evento(ID_evento) ON DELETE CASCADE
);

-- Tabela de Avaliações
CREATE TABLE Avaliacao (
    ID_avaliacao VARCHAR(7) NOT NULL PRIMARY KEY,
    ID_equipe VARCHAR(6) NOT NULL,
    rodada INT NOT NULL CHECK (rodada BETWEEN 1 AND 3),
    tentativa1 INT NOT NULL,
    tentativa2 INT NOT NULL,
    tentativa3 INT NOT NULL,
    superar_gangorra INT NOT NULL,
    superar_intersecao INT NOT NULL,
    desviar_obstaculo INT NOT NULL,
    subir_rampa INT NOT NULL,
    superar_gap INT NOT NULL,
    falha_progresso INT NOT NULL,
    desafio_surpresa BOOLEAN NOT NULL,
    minutos_percorridos INT NOT NULL CHECK (minutos_percorridos BETWEEN 0 AND 300),
    vitimas_certas INT NOT NULL,
    vitimas_invertidas INT NOT NULL,
    ladrilho_chegada INT NOT NULL,
    FOREIGN KEY (ID_equipe) REFERENCES Equipe(ID_equipe) ON DELETE CASCADE,
    UNIQUE (ID_equipe, rodada) -- Uma avaliação por rodada por equipe
);

-- Inserts

INSERT INTO Evento (ID_evento, nome_evento, data_evento) VALUES 
('ROB7X2', 'RoboCup 2025', '2025-07-15'),
('OBR9A1', 'Olimpíada Brasileira de Robótica 2025', '2025-08-10'),
('FTC5B3', 'FIRST Tech Challenge 2025', '2025-09-20'),
('FRC8Z7', 'FIRST Robotics Competition 2025', '2025-03-05'),
('WER6M5', 'World Educational Robot Contest', '2025-06-12'),
('SUM4H2', 'Sumô de Robôs Internacional', '2025-04-18'),
('INF3P9', 'Inatel Robotics National Cup', '2025-10-22'),
('LAT2X6', 'Latin American Robotics Competition', '2025-05-30'),
('RIO7Q4', 'RioBotz Open', '2025-11-05');

INSERT INTO Equipe (ID_equipe, ID_evento, nome_equipe, orientador, instituicao, capitao, membro2, membro3, membro4, pontuacao_rodada1, pontuacao_rodada2, pontuacao_rodada3) VALUES 
-- Equipes da RoboCup 2025
('ROBZP1', 'ROB7X2', 'RoboMasters', 'Dr. João Silva', 'Universidade X', 'Carlos Mendes', 'Ana Pereira', 'Rafael Lima', NULL, 85, 90, 88),
('ROBWQ2', 'ROB7X2', 'CyberTitans', 'Prof. Sandra Costa', 'Instituto Federal Y', 'Lucas Souza', 'Bruna Castro', 'Tiago Alves', 'Mariana Rocha', 75, 78, 80),
('ROBYT3', 'ROB7X2', 'MechaBotz', 'Eng. Pedro Tavares', 'Colégio Técnico Z', 'Ricardo Borges', 'Juliana Lima', 'Fernando Meireles', NULL, 92, 89, 95),
('ROBXA4', 'ROB7X2', 'AI Runners', 'Dra. Fernanda Luz', 'Centro Tecnológico Alfa', 'Paula Gomes', 'Bruno Ferreira', 'Marta Dias', 'Daniel Martins', 88, 87, 90),
('ROBGK5', 'ROB7X2', 'Omega Robotics', 'Prof. André Couto', 'Escola Estadual Delta', 'André Ramos', 'Camila Oliveira', 'Rodrigo Santos', NULL, 80, 83, 85),

-- Equipes da OBR 2025
('OBRTG1', 'OBR9A1', 'TechStorm', 'Dr. Luiz Matos', 'Universidade Beta', 'Gabriel Oliveira', 'Vanessa Lima', 'Renato Souza', NULL, 79, 84, 81),
('OBRQX2', 'OBR9A1', 'Rescue Bots', 'Prof. Ricardo Mendes', 'Colégio Robótica', 'Julio César', 'Flávia Costa', 'Renan Melo', 'Amanda Nunes', 85, 88, 90),
('OBRYP3', 'OBR9A1', 'Xtreme Mechanics', 'Dra. Alice Fernandes', 'Escola Técnica Gamma', 'Mário Duarte', 'Beatriz Freitas', 'Lucas Mendes', NULL, 77, 79, 75),
('OBRNA4', 'OBR9A1', 'Neon Circuit', 'Eng. Carlos Andrade', 'Faculdade Omega', 'Débora Castro', 'Roberto Lima', 'Sabrina Torres', NULL, 90, 93, 91),
('OBRPL5', 'OBR9A1', 'Infinity Bots', 'Prof. Márcia Souza', 'Instituto Delta', 'Henrique Alves', 'Tatiane Moreira', 'Felipe Costa', 'Natalia Ferreira', 82, 85, 88),

-- Equipes da FIRST Tech Challenge 2025
('FTCFJ1', 'FTC5B3', 'Byte Force', 'Dr. Eduardo Campos', 'Escola Sigma', 'Caio Amaral', 'Rafaela Mendes', 'Douglas Lima', NULL, 75, 79, 81),
('FTCPM2', 'FTC5B3', 'Alpha Dynamics', 'Prof. Fernanda Ribeiro', 'Centro Robótico', 'Rodrigo Souza', 'Tatiane Nascimento', 'Isabela Martins', 'Victor Hugo', 90, 91, 89),
('FTCKL3', 'FTC5B3', 'CyberKnights', 'Dra. Mariana Neves', 'Instituto Robô Tech', 'Eduardo Lima', 'Bianca Santos', 'Fernando Gomes', NULL, 86, 84, 87),
('FTCSZ4', 'FTC5B3', 'Rocket Minds', 'Eng. Jorge Almeida', 'Universidade Next', 'Marina Silva', 'André Costa', 'Lucas Fonseca', 'Sara Martins', 79, 82, 80),
('FTCXM5', 'FTC5B3', 'MechWarriors', 'Prof. Ricardo Silva', 'Faculdade StarBots', 'Matheus Rocha', 'Amanda Cruz', 'Rafael Soares', NULL, 91, 89, 90),

-- Equipes da FIRST Robotics Competition 2025
('FRCCP1', 'FRC8Z7', 'ThunderBots', 'Dr. João Batista', 'Colégio Elite', 'Alberto Neves', 'Patrícia Duarte', 'Fernando Andrade', NULL, 80, 85, 82),
('FRCTJ2', 'FRC8Z7', 'Robotic Legends', 'Prof. Ana Clara', 'Instituto HighTech', 'Bruno Mendes', 'Gabriela Souza', 'Raul Tavares', 'Camila Lima', 87, 89, 91),
('FRCSG3', 'FRC8Z7', 'Iron Minds', 'Dra. Sofia Santos', 'Universidade Epsilon', 'Marcos Lima', 'Isabela Duarte', 'Renato Ribeiro', NULL, 92, 94, 90),
('FRCXP4', 'FRC8Z7', 'MechaStorm', 'Eng. Daniel Farias', 'Faculdade RobôLab', 'Tatiane Oliveira', 'Ricardo Souza', 'Vanessa Nogueira', NULL, 85, 83, 88),
('FRCKB5', 'FRC8Z7', 'TechnoBlaze', 'Prof. Alexandre Rocha', 'Escola Futuro', 'Leandro Costa', 'Bruna Silva', 'Rodrigo Freitas', 'Marta Carvalho', 90, 91, 89),

-- Equipes do World Educational Robot Contest
('WERJB1', 'WER6M5', 'CyberPioneers', 'Dr. Gustavo Souza', 'Escola Técnica 21', 'Carlos Lima', 'Juliana Almeida', 'Renato Nogueira', NULL, 78, 80, 79),
('WERXA2', 'WER6M5', 'Robolution', 'Prof. Sandra Almeida', 'Colégio TechPlus', 'Amanda Moura', 'Raul Oliveira', 'Isabela Ribeiro', NULL, 85, 86, 87),
('WERQU3', 'WER6M5', 'Titanium Circuit', 'Dra. Fernanda Mendes', 'Faculdade Nexus', 'Mário Souza', 'Tatiane Campos', 'Gabriel Santos', 'Lucas Rocha', 90, 92, 91),
('WERLG4', 'WER6M5', 'StormRunners', 'Eng. Ricardo Tavares', 'Universidade do Futuro', 'Sabrina Lima', 'Anderson Duarte', 'Patrícia Martins', NULL, 88, 89, 90),
('WERFT5', 'WER6M5', 'Xenon Bots', 'Prof. Roberto Freitas', 'Instituto RobôAvançado', 'Hugo Costa', 'Beatriz Souza', 'Daniel Castro', 'Marina Alves', 85, 87, 86);
 
-- Equipes do Sumô de Robôs Internacional
('SUMXY1', 'SUM4H2', 'Iron Titans', 'Dr. Eduardo Tavares', 'Universidade Robótica', 'Carlos Mendes', 'Ana Souza', 'Rafael Lima', NULL, 92, 95, 94),
('SUMTR2', 'SUM4H2', 'Steel Warriors', 'Prof. Sandra Castro', 'Instituto Federal Y', 'Lucas Pereira', 'Bruna Costa', 'Tiago Alves', NULL, 88, 90, 89),
('SUMGK3', 'SUM4H2', 'Mecha Samurai', 'Eng. Pedro Lima', 'Escola Técnica Z', 'Ricardo Borges', 'Juliana Lima', 'Fernando Meireles', 'Mariana Rocha', 94, 97, 96),
('SUMOP4', 'SUM4H2', 'Cyber Sumô', 'Dra. Fernanda Luz', 'Centro Tecnológico Alfa', 'Paula Gomes', 'Bruno Ferreira', 'Marta Dias', NULL, 85, 88, 90),
('SUMBZ5', 'SUM4H2', 'TitanBots', 'Prof. André Couto', 'Escola Estadual Delta', 'André Ramos', 'Camila Oliveira', 'Rodrigo Santos', 'Daniel Martins', 87, 89, 91),

-- Equipes do Inatel Robotics National Cup
('INFQW1', 'INF3P9', 'Byte Smashers', 'Dr. Luiz Matos', 'Universidade Beta', 'Gabriel Oliveira', 'Vanessa Lima', 'Renato Souza', NULL, 79, 84, 81),
('INFRT2', 'INF3P9', 'Tech Explorers', 'Prof. Ricardo Mendes', 'Colégio Robótica', 'Julio César', 'Flávia Costa', 'Renan Melo', 'Amanda Nunes', 85, 88, 90),
('INFJM3', 'INF3P9', 'Quantum Mechanics', 'Dra. Alice Fernandes', 'Escola Técnica Gamma', 'Mário Duarte', 'Beatriz Freitas', 'Lucas Mendes', NULL, 77, 79, 75),
('INFBP4', 'INF3P9', 'AI Circuit', 'Eng. Carlos Andrade', 'Faculdade Omega', 'Débora Castro', 'Roberto Lima', 'Sabrina Torres', NULL, 90, 93, 91),
('INFTY5', 'INF3P9', 'NeoStorm', 'Prof. Márcia Souza', 'Instituto Delta', 'Henrique Alves', 'Tatiane Moreira', 'Felipe Costa', 'Natalia Ferreira', 82, 85, 88),

-- Equipes do Latin American Robotics Competition
('LATVC1', 'LAT2X6', 'Fusion Mechanics', 'Dr. João Batista', 'Colégio Elite', 'Alberto Neves', 'Patrícia Duarte', 'Fernando Andrade', NULL, 80, 85, 82),
('LATKP2', 'LAT2X6', 'RoboFusion', 'Prof. Ana Clara', 'Instituto HighTech', 'Bruno Mendes', 'Gabriela Souza', 'Raul Tavares', 'Camila Lima', 87, 89, 91),
('LATSD3', 'LAT2X6', 'Mecha Titans', 'Dra. Sofia Santos', 'Universidade Epsilon', 'Marcos Lima', 'Isabela Duarte', 'Renato Ribeiro', NULL, 92, 94, 90),
('LATXL4', 'LAT2X6', 'Storm Riders', 'Eng. Daniel Farias', 'Faculdade RobôLab', 'Tatiane Oliveira', 'Ricardo Souza', 'Vanessa Nogueira', NULL, 85, 83, 88),
('LATGB5', 'LAT2X6', 'Cyber Warriors', 'Prof. Alexandre Rocha', 'Escola Futuro', 'Leandro Costa', 'Bruna Silva', 'Rodrigo Freitas', 'Marta Carvalho', 90, 91, 89),

-- Equipes do RioBotz Open
('RIOZR1', 'RIO7Q4', 'SteelStorm', 'Dr. Gustavo Souza', 'Escola Técnica 21', 'Carlos Lima', 'Juliana Almeida', 'Renato Nogueira', NULL, 78, 80, 79),
('RIOXP2', 'RIO7Q4', 'Nano Titans', 'Prof. Sandra Almeida', 'Colégio TechPlus', 'Amanda Moura', 'Raul Oliveira', 'Isabela Ribeiro', NULL, 85, 86, 87),
('RIOKY3', 'RIO7Q4', 'Titan Force', 'Dra. Fernanda Mendes', 'Faculdade Nexus', 'Mário Souza', 'Tatiane Campos', 'Gabriel Santos', 'Lucas Rocha', 90, 92, 91),
('RIOLT4', 'RIO7Q4', 'Vortex', 'Eng. Ricardo Tavares', 'Universidade do Futuro', 'Sabrina Lima', 'Anderson Duarte', 'Patrícia Martins', NULL, 88, 89, 90),
('RIOBD5', 'RIO7Q4', 'Quantum Runners', 'Prof. Roberto Freitas', 'Instituto RobôAvançado', 'Hugo Costa', 'Beatriz Souza', 'Daniel Castro', 'Marina Alves', 85, 87, 86);


