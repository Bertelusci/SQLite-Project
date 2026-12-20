-- ==========================================
-- ESCOLA - QUERIES E VIEWS
-- ==========================================


-- ==========================================
-- 1. DEPARTAMENTO ADMINISTRATIVO
-- ==========================================

-- Query 01: Lista de alunos por ordem alfabética

SELECT * FROM Aluno
ORDER BY Nome ASC;


-- Query 02: Alunos com o respetivo curso e turma

SELECT Aluno.Nome AS Aluno,
       Turma.Id_Turma,
       Curso.Nome AS Curso
FROM Aluno
JOIN Turma ON Aluno.Id_Turma = Turma.Id_Turma
JOIN Curso ON Turma.Id_Curso = Curso.Id_Curso;


-- Query 03: Contactos telefónicos dos alunos

SELECT Aluno.Nome, TelefoneAluno.Telefone
FROM Aluno
JOIN TelefoneAluno
ON Aluno.Id_Aluno = TelefoneAluno.Id_Aluno
ORDER BY Aluno.Nome;


-- Query 04: Número de alunos por turma

SELECT Turma.Id_Turma,
       COUNT(Aluno.Id_Aluno) AS Total_Alunos
FROM Turma
LEFT JOIN Aluno
ON Turma.Id_Turma = Aluno.Id_Turma
GROUP BY Turma.Id_Turma;


-- Query 05: Alunos com mais de um contacto telefónico

SELECT Aluno.Nome,
       COUNT(TelefoneAluno.Id_Telefone) AS Total_Telefones
FROM Aluno
JOIN TelefoneAluno
ON Aluno.Id_Aluno = TelefoneAluno.Id_Aluno
GROUP BY Aluno.Id_Aluno, Aluno.Nome
HAVING COUNT(TelefoneAluno.Id_Telefone) > 1;


-- ==========================================
-- 2. DEPARTAMENTO DE GESTÃO
-- ==========================================

-- Query 06: Número de alunos por curso

SELECT Curso.Nome,
       COUNT(Aluno.Id_Aluno) AS Total_Alunos
FROM Curso
LEFT JOIN Turma ON Curso.Id_Curso = Turma.Id_Curso
LEFT JOIN Aluno ON Turma.Id_Turma = Aluno.Id_Turma
GROUP BY Curso.Id_Curso, Curso.Nome
ORDER BY Total_Alunos DESC;


-- Query 07: Distribuição dos funcionários por departamento

SELECT TipoFuncionario.Departamento,
       COUNT(Funcionario.Id_Funcionario) AS Total_Funcionarios
FROM TipoFuncionario
LEFT JOIN Funcionario
ON TipoFuncionario.Id_Tipofuncionario =
   Funcionario.Id_Tipofuncionario
GROUP BY TipoFuncionario.Departamento;


-- Query 08: Número de funcionários internos e externos

SELECT TipoFuncionario.Tipo_Colaboracao,
       COUNT(Funcionario.Id_Funcionario) AS Total
FROM Funcionario
JOIN TipoFuncionario
ON Funcionario.Id_Tipofuncionario =
   TipoFuncionario.Id_Tipofuncionario
GROUP BY TipoFuncionario.Tipo_Colaboracao;


-- Query 09: Distribuição dos cursos por modalidade

SELECT Modalidade, COUNT(*) AS Total_Cursos
FROM Curso
GROUP BY Modalidade;


-- Query 10: Cursos ordenados por duração

SELECT Nome, Duracao, Modalidade
FROM Curso
ORDER BY Duracao DESC;


-- ==========================================
-- 3. DEPARTAMENTO DOCENTE
-- ==========================================

-- Query 11: Lista de docentes internos e externos

SELECT Funcionario.Nome,
       TipoFuncionario.Tipo_Colaboracao
FROM Funcionario
JOIN TipoFuncionario
ON Funcionario.Id_Tipofuncionario =
   TipoFuncionario.Id_Tipofuncionario
WHERE TipoFuncionario.Departamento = 'Docente';


-- Query 12: Turmas atribuídas a cada docente

SELECT Funcionario.Nome AS Docente,
       Turma.Id_Turma,
       Curso.Nome AS Curso
FROM Funcionario
JOIN Turma_Funcionario
ON Funcionario.Id_Funcionario =
   Turma_Funcionario.Id_Funcionario
JOIN Turma
ON Turma_Funcionario.Id_Turma = Turma.Id_Turma
JOIN Curso
ON Turma.Id_Curso = Curso.Id_Curso
JOIN TipoFuncionario
ON Funcionario.Id_Tipofuncionario =
   TipoFuncionario.Id_Tipofuncionario
WHERE TipoFuncionario.Departamento = 'Docente'
ORDER BY Funcionario.Nome;


-- Query 13: Lista de alunos do docente Pedro

SELECT Aluno.Nome AS Aluno, Aluno.Id_Turma
FROM Aluno
JOIN Turma_Funcionario
ON Aluno.Id_Turma = Turma_Funcionario.Id_Turma
JOIN Funcionario
ON Turma_Funcionario.Id_Funcionario =
   Funcionario.Id_Funcionario
WHERE Funcionario.Id_Funcionario = 4;


-- Query 14: Número de turmas por docente

SELECT Funcionario.Nome AS Docente,
       COUNT(Turma_Funcionario.Id_Turma) AS Total_Turmas
FROM Funcionario
JOIN TipoFuncionario
ON Funcionario.Id_Tipofuncionario =
   TipoFuncionario.Id_Tipofuncionario
LEFT JOIN Turma_Funcionario
ON Funcionario.Id_Funcionario =
   Turma_Funcionario.Id_Funcionario
WHERE TipoFuncionario.Departamento = 'Docente'
GROUP BY Funcionario.Id_Funcionario, Funcionario.Nome
ORDER BY Total_Turmas DESC;


-- Query 15: Turmas com mais de um docente

SELECT Turma_Funcionario.Id_Turma,
       COUNT(*) AS Total_Docentes
FROM Turma_Funcionario
JOIN Funcionario
ON Turma_Funcionario.Id_Funcionario =
   Funcionario.Id_Funcionario
JOIN TipoFuncionario
ON Funcionario.Id_Tipofuncionario =
   TipoFuncionario.Id_Tipofuncionario
WHERE TipoFuncionario.Departamento = 'Docente'
GROUP BY Turma_Funcionario.Id_Turma
HAVING COUNT(*) > 1;


-- ==========================================
-- 4. DEPARTAMENTO DE SUPORTE INFORMÁTICO
-- ==========================================

-- Query 16: Cursos em modalidade remota

SELECT Nome, Duracao
FROM Curso
WHERE Modalidade = 'Remoto';


-- Query 17: Alunos que frequentam cursos remotos

SELECT Aluno.Nome, Curso.Nome AS Curso
FROM Aluno
JOIN Turma ON Aluno.Id_Turma = Turma.Id_Turma
JOIN Curso ON Turma.Id_Curso = Curso.Id_Curso
WHERE Curso.Modalidade = 'Remoto';


-- Query 18: Alunos sem contacto telefónico registado

SELECT Aluno.Id_Aluno, Aluno.Nome
FROM Aluno
LEFT JOIN TelefoneAluno
ON Aluno.Id_Aluno = TelefoneAluno.Id_Aluno
WHERE TelefoneAluno.Id_Telefone IS NULL;


-- ==========================================
-- 5. GESTÃO DE EMPRESAS SUBCONTRATADAS
-- ==========================================

-- Query 19: Diretório de empresas subcontratadas

SELECT Nome, Departamento, Rua, Codigo_Postal, Cidade
FROM TipoSubcontratado
ORDER BY Departamento ASC;


-- Query 20: Número de empresas por departamento

SELECT Departamento,
       COUNT(*) AS Total_Empresas
FROM TipoSubcontratado
GROUP BY Departamento;


-- ==========================================
-- 6. VIEWS - VISTAS
-- ==========================================

-- Instrução 21: Criar a vista de alunos, turmas e cursos

CREATE VIEW IF NOT EXISTS Vista_Alunos_Cursos AS
SELECT Aluno.Nome AS Aluno,
       Turma.Id_Turma,
       Curso.Nome AS Curso
FROM Aluno
JOIN Turma ON Aluno.Id_Turma = Turma.Id_Turma
JOIN Curso ON Turma.Id_Curso = Curso.Id_Curso;


-- Query 22: Consultar a vista de alunos, turmas e cursos

SELECT * FROM Vista_Alunos_Cursos;
