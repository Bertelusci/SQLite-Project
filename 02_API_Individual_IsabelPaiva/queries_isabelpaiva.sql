-- TRABALHO INDIVIDUAL
-- Isabel Paiva
-- Tabela: Funcionario

-- 1. GET - Consultar funcionários
SELECT * FROM Funcionario;

-- 2. POST - Criar funcionário
INSERT INTO Funcionario
    (Nome, Id_Tiposubcontratado, Id_Tipofuncionario)
VALUES ('Maria Teste', NULL, 4);

-- 3. PUT - Atualizar funcionário
UPDATE Funcionario
SET Nome = 'Maria José',
    Id_Tiposubcontratado = NULL,
    Id_Tipofuncionario = 4
WHERE Id_Funcionario = 13;

-- 4. DELETE - Eliminar funcionário
DELETE FROM Funcionario
WHERE Id_Funcionario = 13;