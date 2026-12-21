-- Querie4.sql | DELETE /cursos/<id> | Operacao DELETE
-- Apaga um curso. Se tiver turmas associadas (chave estrangeira),

DELETE FROM Curso
WHERE Id_Curso = :id;
