-- Querie2.sql | POST /cursos | Operacao CREATE (INSERT)
-- Cria um curso novo. 
INSERT INTO Curso (Nome, Tipo, Duracao, Modalidade)
VALUES (:nome, :tipo, :duracao, :modalidade);