
CREATE TABLE IF NOT EXISTS Curso (
    Id_Curso INTEGER PRIMARY KEY,
    Nome TEXT,
    Tipo TEXT,
    Duracao INTEGER,
    Modalidade TEXT
);

CREATE TABLE IF NOT EXISTS Turma (
    Id_Turma INTEGER PRIMARY KEY,
    Id_Curso INTEGER,
    FOREIGN KEY (Id_Curso) REFERENCES Curso(Id_Curso)
);

CREATE TABLE IF NOT EXISTS Aluno (
    Id_Aluno INTEGER PRIMARY KEY,
    Nome TEXT,
    Data_Nascimento TEXT,
    Id_Turma INTEGER,
    FOREIGN KEY (Id_Turma) REFERENCES Turma(Id_Turma)
);

CREATE TABLE IF NOT EXISTS TelefoneAluno (
    Id_Telefone INTEGER PRIMARY KEY,
    Telefone TEXT,
    Id_Aluno INTEGER,
    FOREIGN KEY (Id_Aluno) REFERENCES Aluno(Id_Aluno)
);

CREATE TABLE IF NOT EXISTS TipoFuncionario (
    Id_Tipofuncionario INTEGER PRIMARY KEY,
    Departamento TEXT NOT NULL,
    Tipo_Colaboracao TEXT NOT NULL,
    CHECK (
        Departamento IN (
            'Administrativo',
            'Gestão',
            'Suporte informático',
            'Docente'
        )
    ),
    CHECK (
        Tipo_Colaboracao = 'Interno'
        OR
        (Departamento = 'Docente' AND Tipo_Colaboracao = 'Externo')
    )
);

CREATE TABLE IF NOT EXISTS TipoSubcontratado (
    Id_Tiposubcontratado INTEGER PRIMARY KEY,
    Nome TEXT,
    Departamento TEXT,
    Rua TEXT,
    Codigo_Postal TEXT,
    Cidade TEXT
);

CREATE TABLE IF NOT EXISTS Funcionario (
    Id_Funcionario INTEGER PRIMARY KEY,
    Nome TEXT,
    Id_Tiposubcontratado INTEGER,
    Id_Tipofuncionario INTEGER,
    FOREIGN KEY (Id_Tiposubcontratado) REFERENCES TipoSubcontratado(Id_Tiposubcontratado),
    FOREIGN KEY (Id_Tipofuncionario) REFERENCES TipoFuncionario(Id_Tipofuncionario),
    CHECK (
        (Id_Tipofuncionario IS NOT NULL AND Id_Tiposubcontratado IS NULL)
        OR
        (Id_Tipofuncionario IS NULL AND Id_Tiposubcontratado IS NOT NULL)
    )
);

CREATE TABLE IF NOT EXISTS Curso_Funcionario (
    Id_Curso INTEGER NOT NULL,
    Id_Funcionario INTEGER NOT NULL,
    PRIMARY KEY (Id_Curso, Id_Funcionario),
    FOREIGN KEY (Id_Curso) REFERENCES Curso(Id_Curso),
    FOREIGN KEY (Id_Funcionario) REFERENCES Funcionario(Id_Funcionario)
);

CREATE TABLE IF NOT EXISTS Turma_Funcionario (
    Id_Turma INTEGER NOT NULL,
    Id_Funcionario INTEGER NOT NULL,
    PRIMARY KEY (Id_Turma, Id_Funcionario),
    FOREIGN KEY (Id_Turma) REFERENCES Turma(Id_Turma),
    FOREIGN KEY (Id_Funcionario) REFERENCES Funcionario(Id_Funcionario)
);
