-- Querie1.sql | GET /cursos/<id> | Operacao READ (SELECT)
-- Devolve UM curso pelo Id_Curso.

SELECT Id_Curso   AS id_curso,
       Nome       AS nome,
       Tipo       AS tipo,
       Duracao    AS duracao,
       Modalidade AS modalidade
FROM Curso
WHERE Id_Curso = :id;