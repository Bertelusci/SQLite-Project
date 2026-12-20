
INSERT INTO Curso (Id_Curso, Nome, Tipo, Duracao, Modalidade)
VALUES
    (1, 'CRM Dynamics', 'Formacao', 1000, 'Presencial'),
    (2, 'Salesforce', 'Longa duração', 2000, 'Remoto'),
    (3, 'Programação', 'Intensivo', 500, 'Presencial'),
    (4, 'Marketing Digital', 'Intensivo', 250, 'Remoto'),
    (5, 'Excel', 'Pós-laboral', 25, 'Remoto'),
    (6, 'SQL', 'Pós-laboral', 50, 'Presencial');

INSERT INTO Turma (Id_Turma, Id_Curso)
VALUES
    (101, 1),
    (102, 1),
    (103, 2),
    (104, 3),
    (105, 4),
    (106, 5),
    (107, 6);

INSERT INTO Aluno (Id_Aluno, Nome, Data_Nascimento, Id_Turma)
VALUES
    (1, 'Ana Silva', '1995-03-12', 101),
    (2, 'Marta Santos', '1998-06-20', 101),
    (3, 'João Costa', '1996-09-15', 102),
    (4, 'Pedro Sousa', '1990-04-10', 103),
    (5, 'Maria Lopes', '1999-08-25', 104),
    (6, 'Rita Ferreira', '1997-11-18', 105),
    (7, 'Bruno Martins', '1994-02-14', 106),
    (8, 'Sofia Almeida', '2000-07-22', 107);

INSERT INTO TelefoneAluno (Id_Telefone, Telefone, Id_Aluno)
VALUES
    (1, '910000001', 1),
    (2, '210000002', 1),
    (3, '910000003', 2),
    (4, '910000004', 3),
    (5, '910000005', 4),
    (6, '910000006', 5),
    (7, '910000007', 6),
    (8, '910000008', 7),
    (9, '910000009', 8);

INSERT INTO TipoFuncionario
    (Id_Tipofuncionario, Departamento, Tipo_Colaboracao)
VALUES
    (1, 'Administrativo', 'Interno'),
    (2, 'Gestão', 'Interno'),
    (3, 'Suporte informático', 'Interno'),
    (4, 'Docente', 'Interno'),
    (5, 'Docente', 'Externo');

INSERT INTO TipoSubcontratado
    (Id_Tiposubcontratado, Nome, Departamento, Rua, Codigo_Postal, Cidade)
VALUES
    (1, 'Contas Certas', 'Contabilidade', 'Rua A', '1000-001', 'Lisboa'),
    (2, 'Digital Media', 'Marketing', 'Rua B', '1500-001', 'Lisboa'),
    (3, 'Limpeza Total', 'Limpeza', 'Rua C', '2750-001', 'Cascais'),
    (4, 'Manutenção 360', 'Manutenção', 'Rua D', '2780-001', 'Oeiras');

INSERT INTO Funcionario
    (Id_Funcionario, Nome, Id_Tipofuncionario, Id_Tiposubcontratado)
VALUES
    (1, 'João', 1, NULL),
    (2, 'Marcelo', 2, NULL),
    (3, 'Carolina', 3, NULL),
    (4, 'Pedro', 4, NULL),
    (5, 'Sofia', 5, NULL),
    (6, 'Ricardo', 5, NULL),
    (7, 'Miguel', 5, NULL),
    (8, 'Contas Certas', NULL, 1),
    (9, 'Digital Media', NULL, 2),
    (10, 'Limpeza Total', NULL, 3),
    (11, 'Manutenção 360', NULL, 4);

INSERT INTO Curso_Funcionario
    (Id_Curso, Id_Funcionario)
VALUES
    (1, 1),
    (1, 2),
    (1, 3),
    (1, 4),
    (2, 1),
    (2, 4),
    (2, 5),
    (3, 6),
    (4, 7),
    (5, 5),
    (6, 6);

INSERT INTO Turma_Funcionario
    (Id_Turma, Id_Funcionario)
VALUES
    (101, 4),
    (102, 4),
    (103, 4),
    (103, 5),
    (104, 6),
    (105, 7),
    (106, 5),
    (107, 6);

