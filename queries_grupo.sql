-- Quantos alunos e funcionários estão associados a cada curso?
-- Qual é o número de alunos por funcionário?

SELECT Curso.Nome AS Curso,
       COUNT(DISTINCT Aluno.Id_Aluno) AS Total_Alunos,
       COUNT(DISTINCT Funcionario.Id_Funcionario) AS Total_Funcionarios,
       ROUND(1.0 * COUNT(DISTINCT Aluno.Id_Aluno) /
       COUNT(DISTINCT Funcionario.Id_Funcionario), 2) AS Alunos_por_Funcionario
FROM Curso 
LEFT JOIN Turma 
ON Curso.Id_Curso = Turma.Id_Curso 
LEFT JOIN ALUNO 
ON Turma.Id_Turma = Aluno.Id_Turma
LEFT JOIN CURSO_FUNCIONARIO
ON Curso.Id_Curso = Curso_Funcionario.Id_Curso
LEFT JOIN FUNCIONARIO
ON Curso_Funcionario.Id_Funcionario = Funcionario.Id_Funcionario
GROUP BY Curso.Id_Curso, Curso.Nome;

-- Seleciona toda a info da tabela curso e junta toda a info da tabela curso através do ID_curso, garantindo que nenhum curso fica de fora
-- Queremos todos os registos do Curso 


