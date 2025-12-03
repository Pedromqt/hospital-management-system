CREATE TABLE enfermeiro (
	ocupado					 BOOL NOT NULL DEFAULT False,
	categoria_interna_categoria_id			 BIGINT NOT NULL,
	especialidade_enfermagem_id			 BIGINT NOT NULL,
	funcionario_utilizador_utilizador_id		 BIGINT,
	PRIMARY KEY(funcionario_utilizador_utilizador_id)
);

CREATE TABLE assistente (
	funcionario_utilizador_utilizador_id BIGINT,
	PRIMARY KEY(funcionario_utilizador_utilizador_id)
);

CREATE TABLE especialidade_enfermagem (
	id		 BIGINT,
	nome_especialidade VARCHAR(512) NOT NULL,
	descricao		 VARCHAR(512) NOT NULL,
	PRIMARY KEY(id)
);

CREATE TABLE funcionario (
	info_contrato		 VARCHAR(512) NOT NULL,
	utilizador_utilizador_id BIGINT,
	PRIMARY KEY(utilizador_utilizador_id)
);

CREATE TABLE paciente (
	ocupado			 BOOL NOT NULL DEFAULT False,
	utilizador_utilizador_id BIGINT,
	PRIMARY KEY(utilizador_utilizador_id)
);

CREATE TABLE utilizador (
	utilizador_id	 SERIAL,
	nome		 VARCHAR(512) NOT NULL,
	nome_utilizador VARCHAR(512) NOT NULL,
	password	  TEXT NOT NULL,
	email		 VARCHAR(512) NOT NULL,
	PRIMARY KEY(utilizador_id)
);

CREATE TABLE medico (
	ocupado				 BOOL NOT NULL DEFAULT False,
	especialidade_medicina_id		 BIGINT NOT NULL,
	funcionario_utilizador_utilizador_id BIGINT,
	PRIMARY KEY(funcionario_utilizador_utilizador_id)
);

CREATE TABLE internamento (
	internamento_id		 SERIAL,
	enfermeira_responsavel_id BIGINT,
	PRIMARY KEY(internamento_id)
);

CREATE TABLE consulta (
	consulta_id		SERIAL,
	medico_funcionario_utilizador_utilizador_id BIGINT NOT NULL,
	paciente_utilizador_utilizador_id		 BIGINT NOT NULL,
	PRIMARY KEY(consulta_id)
);

CREATE TABLE cirurgia (
	cirurgia_id			 SERIAL,
	internamento_internamento_id BIGINT NOT NULL,
	paciente_utilizador_utilizador_id BIGINT NOT NULL,
	PRIMARY KEY(cirurgia_id)
);

CREATE TABLE marcacao (
	data_inicio DATE NOT NULL,
	data_final DATE NOT NULL,
	consulta_consulta_id BIGINT,
	cirurgia_cirurgia_id BIGINT
);


CREATE TABLE preco_total (
	preco_total_id SERIAL,
	valor_total FLOAT(8) NOT NULL DEFAULT 0,
	valor_pago FLOAT(8) NOT NULL,
	validade DATE NOT NULL,
	estado_pagamento BOOL NOT NULL DEFAULT False,
	paciente_id BIGINT,
	PRIMARY KEY (preco_total_id)
);

CREATE TABLE pagamento (
	pagamento_id	 SERIAL,
	referencia_preco_total_id BIGINT,
	quantia		 FLOAT(8) NOT NULL,
	data_pagamento	 DATE NOT NULL,
	metodo_pagamento VARCHAR(512) NOT NULL,
	PRIMARY KEY(pagamento_id)
);

CREATE TABLE medicamento (
	medicamento_id BIGINT,
	nome 		 VARCHAR(512) NOT NULL,
	PRIMARY KEY(medicamento_id)
);

CREATE TABLE prescricao_dosagem (
	prescricao_id		 BIGINT,
	descricao			 TEXT NOT NULL,
	dosagem_quantidade		 FLOAT(8) NOT NULL,
	frequencia_toma		 VARCHAR(512) NOT NULL,
	medicamento_medicamento_id	 BIGINT,
	consulta_consulta_id	 BIGINT,
	internamento_internamento_id BIGINT,
	validade				 DATE NOT NULL,
	PRIMARY KEY(prescricao_id,medicamento_medicamento_id)
);

CREATE TABLE efeitos_colaterais (
	efeitos_colaterais_id	 BIGINT NOT NULL,
	gravidade		 VARCHAR(512) NOT NULL,
	probabilidade_ocorrencia FLOAT(8) NOT NULL,
	descricao		 TEXT NOT NULL,
	PRIMARY KEY(efeitos_colaterais_id)
);

CREATE TABLE categoria_interna (
	categoria_id BIGINT,
	nivel	 INTEGER NOT NULL,
	salario	 FLOAT(8),
	PRIMARY KEY(categoria_id)
);

CREATE TABLE licenca_medica (
	data_renovacao				 DATE NOT NULL,
	descricao_licenca				 TEXT NOT NULL,
	medico_funcionario_utilizador_utilizador_id BIGINT NOT NULL
);

CREATE TABLE especialidade_medicina (
	id		 BIGINT,
	nome_especialidade VARCHAR(512) NOT NULL,
	descricao		 VARCHAR(512) NOT NULL,
	PRIMARY KEY(id)
);

CREATE TABLE internamento_assistente (
	internamento_internamento_id			 BIGINT,
	assistente_funcionario_utilizador_utilizador_id BIGINT NOT NULL,
	PRIMARY KEY(internamento_internamento_id)
);

CREATE TABLE cirurgia_enfermeiro (
	cirurgia_cirurgia_id				 BIGINT,
	funcionario_utilizador_utilizador_id BIGINT,
	PRIMARY KEY(cirurgia_cirurgia_id,funcionario_utilizador_utilizador_id)
);

CREATE TABLE cirurgia_medico (
	cirurgia_cirurgia_id			 BIGINT,
	medico_funcionario_utilizador_utilizador_id BIGINT,
	PRIMARY KEY(cirurgia_cirurgia_id,medico_funcionario_utilizador_utilizador_id)
);

CREATE TABLE medicamento_efeitos_colaterais (
	medicamento_medicamento_id		 BIGINT,
	efeitos_colaterais_efeitos_colaterais_id BIGINT,
	PRIMARY KEY(medicamento_medicamento_id,efeitos_colaterais_efeitos_colaterais_id)
);

CREATE TABLE consulta_enfermeiro (
	consulta_consulta_id				 BIGINT,
	funcionario_utilizador_utilizador_id BIGINT,
	PRIMARY KEY(consulta_consulta_id,funcionario_utilizador_utilizador_id)
);

CREATE TABLE internamento_enfermeiro (
	internamento_internamento_id			 BIGINT,
	funcionario_utilizador_utilizador_id BIGINT,
	PRIMARY KEY(internamento_internamento_id,funcionario_utilizador_utilizador_id)
);

ALTER TABLE preco_total ADD CONSTRAINT fk_paciente FOREIGN KEY (paciente_id) REFERENCES paciente(utilizador_utilizador_id);
ALTER TABLE enfermeiro ADD CONSTRAINT enfermeiro_fk2 FOREIGN KEY (categoria_interna_categoria_id) REFERENCES categoria_interna(categoria_id);
ALTER TABLE enfermeiro ADD CONSTRAINT enfermeiro_fk3 FOREIGN KEY (especialidade_enfermagem_id) REFERENCES especialidade_enfermagem(id);
ALTER TABLE enfermeiro ADD CONSTRAINT enfermeiro_fk4 FOREIGN KEY (funcionario_utilizador_utilizador_id) REFERENCES funcionario(utilizador_utilizador_id);
ALTER TABLE assistente ADD CONSTRAINT assistente_fk1 FOREIGN KEY (funcionario_utilizador_utilizador_id) REFERENCES funcionario(utilizador_utilizador_id);
ALTER TABLE especialidade_enfermagem ADD UNIQUE (nome_especialidade);
ALTER TABLE funcionario ADD CONSTRAINT funcionario_fk1 FOREIGN KEY (utilizador_utilizador_id) REFERENCES utilizador(utilizador_id);
ALTER TABLE paciente ADD CONSTRAINT paciente_fk1 FOREIGN KEY (utilizador_utilizador_id) REFERENCES utilizador(utilizador_id);
ALTER TABLE utilizador ADD UNIQUE (nome_utilizador, email);
ALTER TABLE medico ADD CONSTRAINT medico_fk1 FOREIGN KEY (especialidade_medicina_id) REFERENCES especialidade_medicina(id);
ALTER TABLE medico ADD CONSTRAINT medico_fk2 FOREIGN KEY (funcionario_utilizador_utilizador_id) REFERENCES funcionario(utilizador_utilizador_id);
ALTER TABLE internamento ADD UNIQUE (enfermeira_responsavel_id);
ALTER TABLE consulta ADD CONSTRAINT consulta_fk1 FOREIGN KEY (medico_funcionario_utilizador_utilizador_id) REFERENCES medico(funcionario_utilizador_utilizador_id);
ALTER TABLE consulta ADD FOREIGN KEY (paciente_utilizador_utilizador_id) REFERENCES paciente(utilizador_utilizador_id);
ALTER TABLE cirurgia ADD CONSTRAINT cirurgia_fk1 FOREIGN KEY (internamento_internamento_id) REFERENCES internamento(internamento_id);
ALTER TABLE cirurgia ADD FOREIGN KEY (paciente_utilizador_utilizador_id) REFERENCES paciente(utilizador_utilizador_id);
ALTER TABLE marcacao ADD FOREIGN KEY (consulta_consulta_id) REFERENCES consulta(consulta_id);
ALTER TABLE marcacao ADD FOREIGN KEY (cirurgia_cirurgia_id) REFERENCES cirurgia(cirurgia_id);
ALTER TABLE pagamento ADD FOREIGN KEY (referencia_preco_total_id) REFERENCES preco_total(preco_total_id);
ALTER TABLE prescricao_dosagem ADD CONSTRAINT prescricao_dosagem_fk1 FOREIGN KEY (medicamento_medicamento_id) REFERENCES medicamento(medicamento_id);
ALTER TABLE prescricao_dosagem ADD CONSTRAINT prescricao_dosagem_fk2 FOREIGN KEY (consulta_consulta_id) REFERENCES consulta(consulta_id);
ALTER TABLE prescricao_dosagem ADD CONSTRAINT prescricao_dosagem_fk3 FOREIGN KEY (internamento_internamento_id) REFERENCES internamento(internamento_id);
ALTER TABLE licenca_medica ADD CONSTRAINT licenca_medica_fk1 FOREIGN KEY (medico_funcionario_utilizador_utilizador_id) REFERENCES medico(funcionario_utilizador_utilizador_id);
ALTER TABLE especialidade_medicina ADD UNIQUE (nome_especialidade);
ALTER TABLE internamento_assistente ADD CONSTRAINT internamento_assistente_fk1 FOREIGN KEY (internamento_internamento_id) REFERENCES internamento(internamento_id);
ALTER TABLE internamento_assistente ADD CONSTRAINT internamento_assistente_fk2 FOREIGN KEY (assistente_funcionario_utilizador_utilizador_id) REFERENCES assistente(funcionario_utilizador_utilizador_id);
ALTER TABLE cirurgia_enfermeiro ADD CONSTRAINT cirurgia_enfermeiro_fk1 FOREIGN KEY (cirurgia_cirurgia_id) REFERENCES cirurgia(cirurgia_id);
ALTER TABLE cirurgia_medico ADD CONSTRAINT cirurgia_medico_fk1 FOREIGN KEY (cirurgia_cirurgia_id) REFERENCES cirurgia(cirurgia_id);
ALTER TABLE cirurgia_medico ADD CONSTRAINT cirurgia_medico_fk2 FOREIGN KEY (medico_funcionario_utilizador_utilizador_id) REFERENCES medico(funcionario_utilizador_utilizador_id);
ALTER TABLE medicamento_efeitos_colaterais ADD CONSTRAINT medicamento_efeitos_colaterais_fk1 FOREIGN KEY (medicamento_medicamento_id) REFERENCES medicamento(medicamento_id);
ALTER TABLE medicamento_efeitos_colaterais ADD CONSTRAINT medicamento_efeitos_colaterais_fk2 FOREIGN KEY (efeitos_colaterais_efeitos_colaterais_id) REFERENCES efeitos_colaterais(efeitos_colaterais_id);
ALTER TABLE consulta_enfermeiro ADD CONSTRAINT consulta_enfermeiro_fk1 FOREIGN KEY (consulta_consulta_id) REFERENCES consulta(consulta_id);
ALTER TABLE internamento_enfermeiro ADD CONSTRAINT internamento_enfermeiro_fk1 FOREIGN KEY (internamento_internamento_id) REFERENCES internamento(internamento_id);
ALTER TABLE cirurgia_enfermeiro ADD CONSTRAINT cirurgia_enfermeiro_fk2 FOREIGN KEY (funcionario_utilizador_utilizador_id) REFERENCES enfermeiro(funcionario_utilizador_utilizador_id);
ALTER TABLE consulta_enfermeiro ADD CONSTRAINT consulta_enfermeiro_fk2 FOREIGN KEY (funcionario_utilizador_utilizador_id) REFERENCES enfermeiro(funcionario_utilizador_utilizador_id);
ALTER TABLE internamento_enfermeiro ADD CONSTRAINT internamento_enfermeiro_fk2 FOREIGN KEY (funcionario_utilizador_utilizador_id) REFERENCES enfermeiro(funcionario_utilizador_utilizador_id);