-- Querie5.sql | GET /cursos/estatisticas/modalidade | ESTATISTICA
-- Agrupa os cursos por modalidade e calcula:

SELECT Modalidade           AS modalidade,
       COUNT(*)             AS total_cursos,
       SUM(Duracao)         AS total_horas,
       ROUND(AVG(Duracao),1) AS media_horas
FROM Curso
GROUP BY Modalidade;