-- Querie3.sql | PUT /cursos/<id> | Operacao UPDATE
-- Atualiza os dados de um curso existente.

UPDATE Curso
SET Nome       = :nome,
    Tipo       = :tipo,
    Duracao    = :duracao,
    Modalidade = :modalidade
WHERE Id_Curso = :id;
 