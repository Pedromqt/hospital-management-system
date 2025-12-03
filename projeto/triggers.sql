CREATE OR REPLACE FUNCTION create_preco_total()
RETURNS TRIGGER AS $$
DECLARE
    paciente_id BIGINT;
BEGIN
    IF NEW.consulta_consulta_id IS NOT NULL THEN
        SELECT paciente_utilizador_utilizador_id INTO paciente_id
        FROM consulta
        WHERE consulta_id = NEW.consulta_consulta_id;
    ELSIF NEW.cirurgia_cirurgia_id IS NOT NULL THEN
        SELECT paciente_utilizador_utilizador_id INTO paciente_id
        FROM cirurgia
        WHERE cirurgia_id = NEW.cirurgia_cirurgia_id;
    END IF;

    INSERT INTO preco_total (valor_total, valor_pago, validade, estado_pagamento, paciente_id)
    VALUES (10000, 0, CURRENT_DATE + INTERVAL '30 days', FALSE, paciente_id);
    
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER after_consulta_insert
AFTER INSERT ON marcacao
FOR EACH ROW
WHEN (NEW.consulta_consulta_id IS NOT NULL)
EXECUTE FUNCTION create_preco_total();

CREATE TRIGGER after_cirurgia_insert
AFTER INSERT ON marcacao
FOR EACH ROW
WHEN (NEW.cirurgia_cirurgia_id IS NOT NULL)
EXECUTE FUNCTION create_preco_total();