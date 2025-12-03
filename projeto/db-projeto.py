import hashlib
import flask
import jwt
import psycopg2
from flask import app, jsonify, request
from datetime import datetime

secret_key = 'superKey'
app = flask.Flask(__name__)

StatusCode = {
    'success': 200,
    'request_error': 400,
    'api_error': 500
}

def connect():
    db = psycopg2.connect(
        user= 'aulaspl',
        password='aulaspl',
        host='127.0.0.1',
        port='5432',
        database='projetobd'
    )
    return db

@app.route('/')
def homepage():
    return """
    Welcome to Healthy Life! <br/>
    Healthy life developed by: <br/>
    Pedro Trindade <br/>
    Leonardo Silva <br/>
    Tomás Loureiro <br/>
    <br/>
    """
    
@app.route('/register/paciente',methods=["POST"])
def registarPaciente():
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if "nome" not in args or "nome_utilizador" not in args or "password" not in args or "email" not in args:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        })
        
    nome = args["nome"]
    nome_utilizador = args["nome_utilizador"]
    password = hashlib.sha256(args["password"].encode()).hexdigest()
    email = args["email"]  
    
    query_utilizador = "INSERT INTO utilizador (nome, nome_utilizador, password, email) VALUES (%s, %s, %s, %s) RETURNING utilizador_id"
    query_paciente = "INSERT INTO paciente (utilizador_utilizador_id) VALUES (%s)"
    response = {}
    
    if user_exists(nome_utilizador):
        return jsonify({
            "status":StatusCode["request_error"],
            "error":f"User {nome_utilizador} already registered"
        })
    
    try:
        with connect() as db:
            with db.cursor() as cursor:
                cursor.execute(query_utilizador, (nome, nome_utilizador, password, email))
                utilizador_id = cursor.fetchone()[0]

                if utilizador_id == 0:
                    response["status"] = StatusCode['success']
                    response["errors"] = f"User {nome_utilizador} could not be registered."
                else:
                    cursor.execute(query_paciente, (utilizador_id,))
                    response["status"] = StatusCode['success']
                    response["results"] = f"{utilizador_id}"
                        
    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()
    return jsonify(response)
    
@app.route('/register/assistente',methods=["POST"])
def registarAssistente():
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if "nome" not in args or "nome_utilizador" not in args or "password" not in args or "email" not in args or "info_contrato" not in args:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        })
        
    nome = args["nome"]
    nome_utilizador = args["nome_utilizador"]
    password = hashlib.sha256(args["password"].encode()).hexdigest()
    email = args["email"]
    info_contrato = args["info_contrato"]
    
    query_utilizador = "INSERT INTO utilizador (nome, nome_utilizador, password, email) VALUES (%s, %s, %s, %s) RETURNING utilizador_id"
    query_funcionario = "INSERT INTO funcionario (info_contrato, utilizador_utilizador_id) VALUES (%s, %s) RETURNING utilizador_utilizador_id"
    query_assistente = "INSERT INTO assistente (funcionario_utilizador_utilizador_id) VALUES (%s) RETURNING funcionario_utilizador_utilizador_id"
    response = {}
    
    if user_exists(nome_utilizador):
        return jsonify({
            "status":StatusCode["request_error"],
            "error":f"User {nome_utilizador} already registered"
        })
        
    
    try:
        with connect() as db:
            with db.cursor() as cursor:
                cursor.execute(query_utilizador, (nome, nome_utilizador, password, email))
                utilizador_id = cursor.fetchone()[0]
                
                if utilizador_id == 0:
                    response["status"] = StatusCode['success']
                    response["errors"] = f"User {nome_utilizador} could not be registered."
                else:
                    cursor.execute(query_funcionario, (info_contrato,utilizador_id,))
                    utilizador_utilizador_id = cursor.fetchone()[0]
                    
                    if utilizador_utilizador_id == 0:
                        response["status"] = StatusCode['success']
                        response["errors"] = f"Funcionário {nome_utilizador} could not be registered."
                    else:
                        cursor.execute(query_assistente,(utilizador_utilizador_id,))
                        assistente_id = cursor.fetchone()[0]
                        if assistente_id == 0:
                            response["status"] = StatusCode['success']
                            response["errors"] = f"User {nome_utilizador} could not be registered."
                        else:
                            response["status"] = StatusCode['success']
                            response["results"] = f"{utilizador_id}"
                            
    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()
    return jsonify(response)

@app.route('/register/enfermeiro',methods=["POST"])
def registarEnfermeiro():
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if "nome" not in args or "nome_utilizador" not in args or "password" not in args or "email" not in args or "info_contrato" not in args or "especialidade" not in args or "posicao_servico" not in args:
        return jsonify({
            "code": StatusCode['request_error'],
            "response": "All parameters must be passed"
        })
        
    nome = args["nome"]
    nome_utilizador = args["nome_utilizador"]
    password = hashlib.sha256(args["password"].encode()).hexdigest()
    email = args["email"]
    info_contrato = args["info_contrato"]
    especialidade = args["especialidade"]
    nivel = args["posicao_servico"]
   
    query_utilizador = "INSERT INTO utilizador (nome, nome_utilizador, password, email) VALUES (%s, %s, %s, %s) RETURNING utilizador_id"
    query_funcionario = "INSERT INTO funcionario (info_contrato, utilizador_utilizador_id) VALUES (%s, %s) RETURNING utilizador_utilizador_id"
    query_enfermeiro = "INSERT INTO enfermeiro (categoria_interna_categoria_id, especialidade_enfermagem_id, funcionario_utilizador_utilizador_id) VALUES (%s, %s, %s) RETURNING funcionario_utilizador_utilizador_id"
   
    response={}
    
    if user_exists(nome_utilizador):
        return jsonify({
            "status":StatusCode["request_error"],
            "error":f"User {nome_utilizador} already registered"
        })
        
    try:
        with connect() as db:
            with db.cursor() as cursor:
                cursor.execute("SELECT categoria_id FROM categoria_interna WHERE nivel = %s", (nivel,))
                res = cursor.fetchone()
                if res is not None:
                    categoria_id = res[0]
                else:
                    return jsonify({
                        "code": StatusCode['request_error'],
                        "response": "Insira uma posição de serviço válida"
                    })
                
                cursor.execute("SELECT id FROM especialidade_enfermagem WHERE nome_especialidade = %s",(especialidade,))
                res = cursor.fetchone()
                if res is not None:
                    especialidade_id = res[0]
                else:
                    return jsonify({
                        "code": StatusCode['request_error'],
                        "response": "Insira uma especialidade de enfermagem válida"
                    })
                cursor.execute(query_utilizador, (nome, nome_utilizador, password, email))
                utilizador_id = cursor.fetchone()[0]
                
                if utilizador_id == 0:
                    response["status"] = StatusCode['request_error']
                    response["errors"] = f"User {nome_utilizador} could not be registered."
                else:
                    cursor.execute(query_funcionario, (info_contrato,utilizador_id,))
                    utilizador_utilizador_id = cursor.fetchone()[0]
                    if utilizador_utilizador_id == 0:
                        response["status"] = StatusCode['request_error']
                        response["errors"] = f"Funcionário {nome_utilizador} could not be registered."
                    else:
                        cursor.execute(query_enfermeiro, (categoria_id, especialidade_id, utilizador_utilizador_id))
                        if cursor.fetchone()[0]==0:
                            response["status"] = StatusCode["request_error"]
                            response["errors"] = f"Enfermeiro {nome_utilizador} could not be registered."
                        else:
                            response["status"] = StatusCode['success']
                            response["results"] = f"{utilizador_id}"
                        
    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()
    return jsonify(response)

@app.route('/register/medico',methods=["POST"])
def registarMedico():
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if "nome" not in args or "nome_utilizador" not in args or "password" not in args or "email" not in args or "info_contrato" not in args or "especialidade" not in args:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        })
        
    nome = args["nome"]
    nome_utilizador = args["nome_utilizador"]
    password = hashlib.sha256(args["password"].encode()).hexdigest()
    email = args["email"]
    info_contrato = args["info_contrato"]
    especialidade = args["especialidade"]
   
    query_utilizador = "INSERT INTO utilizador (nome, nome_utilizador, password, email) VALUES (%s, %s, %s, %s) RETURNING utilizador_id"
    query_funcionario = "INSERT INTO funcionario (info_contrato, utilizador_utilizador_id) VALUES (%s, %s) RETURNING utilizador_utilizador_id"
    query_medico = "INSERT INTO medico (especialidade_medicina_id, funcionario_utilizador_utilizador_id) VALUES (%s, %s) RETURNING funcionario_utilizador_utilizador_id"
   
    response={}
    
    if user_exists(nome_utilizador):
        return jsonify({
            "status":StatusCode["request_error"],
            "error":f"User {nome_utilizador} already registered"
        })
        
    try:
        with connect() as db:
            with db.cursor() as cursor:
                cursor.execute("SELECT id FROM especialidade_medicina WHERE nome_especialidade = %s",(especialidade,))
                res = cursor.fetchone()
                if res is not None:
                    especialidade_id = res[0]
                else:
                    return jsonify({
                        "code": StatusCode['request_error'],
                        "response": "Insira uma especialidade de medicina válida"
                    })
                    
                cursor.execute(query_utilizador, (nome, nome_utilizador, password, email))
                utilizador_id = cursor.fetchone()[0]
                
                if utilizador_id == 0:
                    response["status"] = StatusCode['request_error']
                    response["errors"] = f"User {nome_utilizador} could not be registered."
                else:
                    cursor.execute(query_funcionario, (info_contrato,utilizador_id,))
                    utilizador_utilizador_id = cursor.fetchone()[0]
                    if utilizador_utilizador_id == 0:
                        response["status"] = StatusCode['request_error']
                        response["errors"] = f"Funcionário {nome_utilizador} could not be registered."
                    else:
                        cursor.execute(query_medico, (especialidade_id, utilizador_utilizador_id))
                        if cursor.fetchone()[0]==0:
                            response["status"] = StatusCode['request_error']
                            response["errors"] = f"Medico {nome_utilizador} could not be registered."
                        else:
                            response["status"] = StatusCode['success']
                            response["results"] = f"{utilizador_id}"
                        
    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()
    return jsonify(response)
   
# AJUSTAR DATA DE FIM E VER PORMENORES
@app.route("/consulta",methods=["POST"])   
def registarConsulta():
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if  "especialidade" not in args or "token" not in args or "medico_id" not in args or "data" not in args:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        })
        
    nome_utilizador = (jwt.decode(args["token"], secret_key, algorithms=['HS256']))["nome_utilizador"]
    especialidade = args["especialidade"]
    medico_id = args["medico_id"]
    data = args["data"]
    
    response = {}
    paciente_id = verifica_paciente(nome_utilizador)
    if (paciente_id):
        pass
    else:
        return jsonify({
            "code": StatusCode['request_error'],
            "response": "Você não é um paciente para efetuar a marcação de uma consulta!"
        })
   
    if (verifica_medico_especialidade(medico_id,especialidade)):
        pass
    else:
        return jsonify({
            "code": StatusCode['request_error'],
            "response": "O médico não tem essa especialidade"
        })
        
    query_consulta = "INSERT INTO consulta (medico_funcionario_utilizador_utilizador_id,paciente_utilizador_utilizador_id) VALUES (%s , %s) RETURNING consulta_id"
    query_marcacao = "INSERT INTO marcacao (data_inicio,data_final,consulta_consulta_id) VALUES (%s,%s,%s) RETURNING 1"
    try:
        with connect() as db:
            with db.cursor() as cursor:
                cursor.execute(query_consulta,(medico_id,paciente_id))
                consulta_id = cursor.fetchone()[0]
                if consulta_id != 0:
                    cursor.execute(query_marcacao,(data,data,consulta_id))
                    num = cursor.fetchone()[0]
                    if num !=0:
                        response["status"] = StatusCode["success"]
                        response["results"] = f"{consulta_id}"
                    else:
                        response["status"] = StatusCode['request_error']
                        response["errors"] = f"Consulta do paciente {nome_utilizador} não marcada, volte a tentar."
                else:
                    response["status"] = StatusCode['request_error']
                    response["errors"] = f"Consulta do paciente {nome_utilizador} não marcada, volte a tentar."
            
    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()
    return jsonify(response)
 
@app.route("/consultas/<paciente_id>",methods=["GET"])       
def verConsultas(paciente_id):
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if  "token" not in args or paciente_id is None:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        })
        
    nome_utilizador = (jwt.decode(args["token"], secret_key, algorithms=['HS256']))["nome_utilizador"]
    
    response = {}
    results = []
    flag=0
    
    if (verifica_paciente_paciente_id(nome_utilizador,paciente_id) or verifica_assistente(nome_utilizador)):
        flag=1
    
    query_id = "SELECT * FROM paciente WHERE utilizador_utilizador_id = %s"
    query_consultas="SELECT * FROM consulta WHERE paciente_utilizador_utilizador_id = %s"
    query_info_marcacao = "SELECT * FROM marcacao WHERE consulta_consulta_id = %s"
    query_info_medico = "SELECT utilizador.nome, especialidade_medicina.nome_especialidade FROM medico INNER JOIN utilizador ON medico.funcionario_utilizador_utilizador_id = utilizador.utilizador_id INNER JOIN especialidade_medicina ON medico.especialidade_medicina_id = especialidade_medicina.id WHERE medico.funcionario_utilizador_utilizador_id = %s"
    
    if (flag>0):
        try:
            with connect() as db:
                with db.cursor() as cursor:
                    cursor.execute(query_id,(paciente_id,))
                    res = cursor.fetchone()
                    if res:
                        cursor.execute(query_consultas,(paciente_id,))
                        consultas = cursor.fetchall()
                        if len(consultas)>0:
                            for i in range(len(consultas)):
                                consulta_id = consultas[i][0]
                                medico_id = consultas [i][1]
                                cursor.execute(query_info_marcacao,(consulta_id,))
                                data = cursor.fetchone()[0]
                                cursor.execute(query_info_medico,(medico_id,))
                                info_medico = cursor.fetchone()
                                nome_medico = info_medico[0]
                                especialidade = info_medico[1]
                                
                                results.append({
                                    "id_consulta":consulta_id,
                                    "id_medico":medico_id,
                                    "nome_medico":nome_medico,
                                    "especialidade":especialidade,
                                    "data":str(data)
                                })
                        else:
                            response["status"] = StatusCode['success']
                            response["errors"] = f"Não tem consultas."
                        
                        response["status"] = StatusCode['success']
                        if len(response)>0:
                            response["results"] = results
                    else:
                        response["status"] = StatusCode['success']
                        response["errors"] = f"id do paciente inválido"
                        
        except (Exception, psycopg2.DatabaseError) as error:
            return jsonify({
                "status": StatusCode['api_error'],
                "error": str(error)
            })
    
        finally:
            if db is not None:
                db.close()
        return jsonify(response)
    else:
        return jsonify({
            "code": StatusCode['request_error'],
            "response": "Não tem permissão para ver as consultas!"
        })    
    
@app.route("/cirurgia",methods=["POST"])
def marcarCirurgia():   
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if  "paciente_id" not in args or "token" not in args or "medico_id" not in args or "data" not in args or "nurses" not in args:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        }) 
        
    nome_utilizador = (jwt.decode(args["token"], secret_key, algorithms=['HS256']))["nome_utilizador"]
    id_paciente = args["paciente_id"]
    id_medico = args["medico_id"]
    data = args["data"]

    

    nurses_team = args["nurses"]
    
    for i in range(len(nurses_team)):
        if(verifica_enfermeiro(nurses_team[i][0])):
            pass
        else:
            return jsonify({
                "code": StatusCode['api_error'],
                "response": "Pelo menos um dos ids dos enfermeiros não são corretos!"
            }) 
    if verifica_assistente(nome_utilizador):
        pass
    else:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "Não és um assistente para marcar cirurgias"
        }) 
        
    if verifica_paciente_id(id_paciente):
        pass
    else:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": f"O Paciente {id_paciente} não está registado"
        }) 
    
    if verifica_medico_id(id_medico):
        pass
    else:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": f"O utilizador {id_medico} não é um medico "
        }) 
    
    if "internamento_id" in args:
        query_internamento = "UPDATE internamento SET enfermeira_responsavel_id = %s WHERE internamento_id = %s RETURNING internamento_id"
        internamento_id = args["internamento_id"]
    else:
        query_internamento = "INSERT INTO internamento (enfermeira_responsavel_id) VALUES (%s) RETURNING internamento_id"
    
    query_cirurgia = "INSERT INTO cirurgia (internamento_internamento_id,paciente_utilizador_utilizador_id) VALUES (%s,%s) RETURNING cirurgia_id"
    query_cirurgia_medico = "INSERT INTO cirurgia_medico (cirurgia_cirurgia_id,medico_funcionario_utilizador_utilizador_id) VALUES (%s,%s)"
    query_cirurgia_enfermeiro = "INSERT INTO cirurgia_enfermeiro (cirurgia_cirurgia_id,funcionario_utilizador_utilizador_id) VALUES (%s,%s)"
    query_marcacao = "INSERT INTO marcacao (data_inicio,data_final,cirurgia_cirurgia_id) VALUES (%s,%s,%s) RETURNING 1"
    try:
        with connect() as db:
            with db.cursor() as cursor:
                if "internamento_id" not in args:
                    cursor.execute(query_internamento,(nurses_team[0][0],))
                else:
                    cursor.execute(query_internamento,(nurses_team[0][0],internamento_id))
                intern_id = cursor.fetchone()[0]
                
                if intern_id != 0:
                    cursor.execute(query_cirurgia,(intern_id,id_paciente))
                    cirur_id = cursor.fetchone()[0]
    
                    if cirur_id != 0:
                        cursor.execute(query_cirurgia_medico,(cirur_id,id_medico))
                        
                        for i in range(len(nurses_team)):
                            cursor.execute(query_cirurgia_enfermeiro,(cirur_id,nurses_team[i][0]))
                        cursor.execute(query_marcacao,(data,data,cirur_id))
                        num = cursor.fetchone()[0]
                        if num != 1:
                            return jsonify({
                                "code": StatusCode['api_error'],
                                "response": f"Não foi possivel agender esta cirurgia"
                            }) 
                        else:
                            return jsonify({
                                "status" : StatusCode['success'],
                                "response" : {"internamento_id":intern_id,"cirurgia_id":cirur_id,"paciente_id":id_paciente,"medico_id":id_medico,"data":data}
                            }) 
                           
                    else:
                        return jsonify({
                            "code": StatusCode['api_error'],
                            "response": f"Não foi registar esta cirurgia"
                        }) 
                else:
                    return jsonify({
                        "code": StatusCode['api_error'],
                        "response": f"Internamento criado/atualizado sem sucesso"
                    }) 
                          
    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()


@app.route("/prescricoes",methods=["POST"])
def passarPrescricao():
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if  "descricao" not in args or "medicamentos" not in args or "validade" not in args or "token" not in args:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        }) 
    
    if "consulta_id" in args or "internamento_id"  in args:
        pass
    else:
       return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed in event_id"
        }) 
    for i in range(len(args["medicamentos"])):
        if "dosagem_quantidade" not in (args["medicamentos"])[i] or "nome_medicamento" not in (args["medicamentos"])[i]  or "frequencia_toma" not in (args["medicamentos"])[i] :
            return jsonify({
                "code": StatusCode['api_error'],
                "response": "All parameters must be passed in medicines"
            }) 
    
    descricao = args["descricao"]
    medicamentos = args["medicamentos"]
    nome_utilizador = (jwt.decode(args["token"], secret_key, algorithms=['HS256']))["nome_utilizador"]
    if (verifica_medico(nome_utilizador)):
       pass
    else:
        return jsonify({
            "code": StatusCode['request_error'],
            "response": "Não tens permissões para passar uma prescrição!"
        })
        
    if "consulta_id" in args:
        consulta_id = args["consulta_id"]
    if "internamento_id" in args:
        internamento_id = args["internamento_id"]
    validade = args["validade"]

    query_verifica_consulta = "SELECT * FROM consulta WHERE consulta_id = (%s)"
    query_verifica_internamento = "SELECT * FROM internamento WHERE internamento_id = (%s)"
    query_last_prescri = "SELECT MAX(prescricao_id) FROM prescricao_dosagem"
    query_id_medicamento = "SELECT medicamento_id FROM medicamento WHERE nome = %s"
    query_prescricao = "INSERT INTO prescricao_dosagem (prescricao_id,descricao,dosagem_quantidade,medicamento_medicamento_id,consulta_consulta_id,validade,frequencia_toma) VALUES (%s,%s,%s,%s,%s,%s,%s) RETURNING prescricao_id"
    query_prescricao_2 = "INSERT INTO prescricao_dosagem (prescricao_id,descricao,dosagem_quantidade,medicamento_medicamento_id,internamento_internamento_id,validade,frequencia_toma) VALUES (%s,%s,%s,%s,%s,%s,%s) RETURNING prescricao_id"
    try:
        with connect() as db:
            with db.cursor() as cursor:
                cursor.execute(query_last_prescri)
                res = cursor.fetchone()[0]
                if res is None:
                    prescricao_id = 1
                else:
                    prescricao_id = int(res)+1
                
                
                for i in range(len(medicamentos)):
                    cursor.execute(query_id_medicamento,(medicamentos[i]["nome_medicamento"],))
                    id_medicamento = cursor.fetchone()[0]
                    if id_medicamento != 0 and "consulta_id" in args:
                        cursor.execute(query_verifica_consulta,(consulta_id,))
                        flag = cursor.fetchone()
                        
                        if flag is None:
                            return jsonify({
                            "code": StatusCode['api_error'],
                            "response": "Essa consulta não existe"
                        })
                        cursor.execute(query_prescricao,(prescricao_id,descricao,medicamentos[i]["dosagem_quantidade"],id_medicamento,consulta_id,validade,medicamentos[i]["frequencia_toma"]))
                    elif id_medicamento != 0 and "internamento_id" in args:
                        cursor.execute(query_verifica_internamento,(internamento_id,))
                        flag = cursor.fetchone()
                        if flag is None:
                            return jsonify({
                            "code": StatusCode['api_error'],
                            "response": "Esse internamento não existe"
                        })
                        cursor.execute(query_prescricao_2,(prescricao_id,descricao,medicamentos[i]["dosagem_quantidade"],id_medicamento,internamento_id,validade,medicamentos[i]["frequencia_toma"]))
                    else:
                        return jsonify({
                            "code": StatusCode['api_error'],
                            "response": "Medicamento não disponivel"
                        })
                id = cursor.fetchone()[0]
                return jsonify({
                    "status":StatusCode["success"],
                    "results":id
                })
                        
    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()
   

@app.route("/prescricoes/<paciente_id>",methods=["GET"])
def verPrescricao(paciente_id):
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if  "token" not in args :
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        }) 
    nome_utilizador = (jwt.decode(args["token"], secret_key, algorithms=['HS256']))["nome_utilizador"]
    print(nome_utilizador)
    if verifica_paciente_paciente_id(nome_utilizador,paciente_id) or verifica_funcionario(nome_utilizador):
        pass
    else:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "Não tens permissão para ver as prescrições deste paciente"
        }) 
    query = "SELECT pd.* FROM prescricao_dosagem pd LEFT JOIN consulta c ON pd.consulta_consulta_id = c.consulta_id LEFT JOIN internamento i ON pd.internamento_internamento_id = i.internamento_id LEFT JOIN cirurgia ci ON ci.internamento_internamento_id = i.internamento_id WHERE c.paciente_utilizador_utilizador_id = (%s) OR ci.paciente_utilizador_utilizador_id = (%s);"
    query_medicamento = "SELECT nome FROM medicamento WHERE medicamento_id = (%s)"
    results = []
    try:
        with connect() as db:
            with db.cursor() as cursor:
                cursor.execute(query,(paciente_id,paciente_id))
                res = cursor.fetchall()
                
                for i in range(len(res)):
                    cursor.execute(query_medicamento,(res[i][4],))
                    nome_medicamento = cursor.fetchone()[0]
                    results.append(
                        {
                            "prescricao_id":res[i][0],
                            "descricao":res[i][1],
                            "dosagem_quantidade":res[i][2],
                            "nome_medicamento":nome_medicamento,
                            "validade":str(res[i][7]),
                            "frequencia_toma":res[i][3]
                        }
                    )
    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({    
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()
    return jsonify({"Sucess":StatusCode["success"],"resuls":results})

@app.route("/contas/<conta_id>",methods=["POST"])
def pagarConta(conta_id):
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if  "token" not in args or "quantia" not in args or "metodo_pagamento" not in args :
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        }) 
    nome_utilizador = (jwt.decode(args["token"], secret_key, algorithms=['HS256']))["nome_utilizador"]
    if verifica_paciente(nome_utilizador):
        pass
    else:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "Apenas pacientes podem pagar"
        })
        
    quantia = args["quantia"]
    metodo_pagamento = args["metodo_pagamento"]
    
    query="SELECT utilizador_utilizador_id FROM paciente WHERE utilizador_utilizador_id = (SELECT utilizador_id FROM utilizador WHERE nome_utilizador = %s)"
    query_conta = "SELECT * FROM preco_total WHERE preco_total_id = (%s) AND paciente_id = (%s)"
    query_update_conta = "UPDATE preco_total SET estado_pagamento = (%s), valor_pago = (%s) WHERE preco_total_id = (%s)"
    query_registar_pagamento = "INSERT INTO pagamento (referencia_preco_total_id,quantia,data_pagamento,metodo_pagamento) VALUES (%s,%s,%s,%s)"
    try:
        with connect() as db:
            with db.cursor() as cursor:
                cursor.execute(query,(nome_utilizador,))
                paciente_id = cursor.fetchone()[0]
                cursor.execute(query_conta,(conta_id,paciente_id))
                res = cursor.fetchone()
                if res is not None:
                    data_atual = datetime.now().date()
                    valor_total = res[1]
                    valor_pago = res[2]
                    valor_pago += float(quantia)
                    if valor_pago >= valor_total:
                        pago = True
                        remaining_value = 0 
                    else:
                        pago = False
                        remaining_value = valor_total-valor_pago
                    
                    cursor.execute(query_update_conta,(pago,valor_pago,res[0]))
                    cursor.execute(query_registar_pagamento,(res[0],float(quantia),str(data_atual),metodo_pagamento))
                    return jsonify({
                        "code": StatusCode['success'],
                        "results": f"Valor restante:{remaining_value}"
                    })
                else:
                    return jsonify({
                        "code": StatusCode['sucess'],
                        "response": "Não existem contas para pagar"
                    })
               
    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()

@app.route("/top3",methods=["GET"])
def top3():
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if  "token" not in args :
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        }) 
    nome_utilizador = (jwt.decode(args["token"], secret_key, algorithms=['HS256']))["nome_utilizador"]
    if verifica_assistente(nome_utilizador):
        pass
    else:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "Não tens permissão para verificar o top 3 !"
        })
        
    query = "SELECT paciente_id, SUM(valor_total) as total_spent FROM preco_total WHERE estado_pagamento = True GROUP BY paciente_id ORDER BY total_spent DESC LIMIT 3;"
    results = []
    try:
        with connect() as db:
            with db.cursor() as cursor:
                cursor.execute(query)
                res = cursor.fetchall()
                if res is not None:
                    query_procedures = """
                            SELECT 
                                u.nome AS NomePaciente,
                                c.consulta_id AS ProcedimentoID,
                                'Consulta' AS TipoProcedimento,
                                c.medico_funcionario_utilizador_utilizador_id AS MedicoID,
                                m.data_inicio AS DataProcedimento
                            FROM 
                                consulta c
                            JOIN 
                                paciente p ON c.paciente_utilizador_utilizador_id = p.utilizador_utilizador_id
                            JOIN 
                                utilizador u ON p.utilizador_utilizador_id = u.utilizador_id
                            JOIN 
                                marcacao m ON c.consulta_id = m.consulta_consulta_id
                            WHERE 
                                p.utilizador_utilizador_id = %s

                            UNION ALL

                            SELECT 
                                u.nome AS NomePaciente,
                                cg.cirurgia_id AS ProcedimentoID,
                                'Cirurgia' AS TipoProcedimento,
                                cm.medico_funcionario_utilizador_utilizador_id AS MedicoID,
                                m.data_inicio AS DataProcedimento
                            FROM 
                                cirurgia cg
                            JOIN 
                                paciente p ON cg.paciente_utilizador_utilizador_id = p.utilizador_utilizador_id
                            JOIN 
                                utilizador u ON p.utilizador_utilizador_id = u.utilizador_id
                            JOIN 
                                marcacao m ON cg.cirurgia_id = m.cirurgia_cirurgia_id
                            JOIN 
                                cirurgia_medico cm ON cg.cirurgia_id = cm.cirurgia_cirurgia_id
                            WHERE 
                                p.utilizador_utilizador_id = %s;
                            """

                    for i in range(len(res)):
                        cursor.execute(query_procedures,(res[i][0],res[i][0]))
                        resu = cursor.fetchall()
                        aux = []
                        flag = 0
                        print(res[i])
                        aux.append({
                                    "nome_paciente":resu[i][0],
                                    "total_gasto":res[i][1]
                                })
                        for j in range(len(resu)):
                            aux.append(
                                {
                                    "tipo de procedimento":resu[j][2],
                                    "id_procedimento":resu[j][1],
                                    "medico_id":resu[j][3],
                                    "data":str(resu[j][4])
                                }
                            )
                        if len(aux)>0:
                            results.append(aux)
                    return jsonify({
                        "code": StatusCode['success'],
                        "results": results
                    })
                else:
                    jsonify({
                        "code": StatusCode['api_error'],
                        "response": "Não há gastos dos clientes neste hospital"
                    })
                        
            
    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()
    return jsonify({"Sucess":StatusCode["success"]})

@app.route("/daily/<data>",methods=["GET"])
def daily(data):
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if  "token" not in args :
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        }) 
    nome_utilizador = (jwt.decode(args["token"], secret_key, algorithms=['HS256']))["nome_utilizador"]
    if verifica_assistente(nome_utilizador):
        pass
    else:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "Não tens permissões"
        })
    query = "SELECT (SELECT SUM(quantia) FROM pagamento WHERE data_pagamento = %s) AS amount_spent, COUNT(DISTINCT cirurgia.cirurgia_id) AS surgeries, COUNT(DISTINCT prescricao_dosagem.prescricao_id) AS prescriptions FROM marcacao LEFT JOIN cirurgia ON marcacao.cirurgia_cirurgia_id = cirurgia.cirurgia_id LEFT JOIN prescricao_dosagem ON marcacao.consulta_consulta_id = prescricao_dosagem.consulta_consulta_id WHERE marcacao.data_inicio = %s;"
    data = datetime.strptime(data, '%Y-%m-%d').date()
    try:
        with connect() as db:
            with db.cursor() as cursor:
                cursor.execute(query, (data, data))
                result = cursor.fetchone()

                return jsonify({
                    "status": StatusCode["success"],
                    "results": {
                        "amount_spent": result[0],
                        "surgeries": result[1],
                        "prescriptions": result[2]
                    }
                })
                
                        
            
    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()

@app.route("/report",methods=["GET"])
def report():
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })
    if  "token" not in args :
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        }) 
    nome_utilizador = (jwt.decode(args["token"], secret_key, algorithms=['HS256']))["nome_utilizador"]
    if verifica_assistente(nome_utilizador):
        pass
    else:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "Não tens permissões"
        })
    query = "SELECT TO_CHAR(m.data_inicio,'YYYY-MM') AS month, u.nome AS doctor, COUNT(c.cirurgia_id) AS total_surgeries FROM marcacao m JOIN cirurgia c ON m.cirurgia_cirurgia_id = c.cirurgia_id JOIN cirurgia_medico cm ON c.cirurgia_id = cm.cirurgia_cirurgia_id JOIN utilizador u ON cm.medico_funcionario_utilizador_utilizador_id = u.utilizador_id WHERE m.data_inicio >= DATE_TRUNC('month', CURRENT_DATE) - INTERVAL '12 months' GROUP BY TO_CHAR(m.data_inicio,'YYYY-MM'), u.nome ORDER BY month, total_surgeries DESC;"
    try:
        with connect() as db:
            with db.cursor() as cursor:
                cursor.execute(query)
                results = cursor.fetchall()

                report = []
                current_month = None
                
                for linha in results:
                    if linha[0] != current_month:
                        report.append({
                            "mês": linha[0],
                            "medico": linha[1],
                            "cirurgias": linha[2]
                        })
                        current_month = linha[0]
                if (len(report))>0:
                    return jsonify({
                        "status": StatusCode["success"],
                        "results": report
                        })
                else:
                    return jsonify({
                        "status": StatusCode["success"],
                        "response":"Não há cirurgias"
                        })

    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()

@app.route("/user", methods=["PUT"])
def login():
    try:
        args = request.get_json()
    except: 
        return jsonify({
            "status": StatusCode['api_error'],
            "error": "no args"
        })

    if "nome_utilizador" not in args or "password" not in args:
        return jsonify({
            "code": StatusCode['api_error'],
            "response": "All parameters must be passed"
        })

    nome_utilizador = args["nome_utilizador"]
    password = hashlib.sha256(args["password"].encode()).hexdigest()

    query = "SELECT password FROM utilizador WHERE nome_utilizador = %s"
    response = {}
    db=connect()
    cursor=db.cursor()
    try:
        cursor.execute(query, (nome_utilizador,))
        if cursor.rowcount == 0:
            response["status"] = StatusCode['success']
            response["errors"] = f"User {nome_utilizador} not found."
        else:
            row = cursor.fetchone()
            if password == row[0]:
                response["status"] = StatusCode['success']
                response["token"] = jwt.encode({'nome_utilizador': nome_utilizador}, secret_key, algorithm='HS256')
            else:
                response["status"] = StatusCode['success']
                response["errors"] = "Wrong Password"
                        
    except (Exception, psycopg2.DatabaseError) as error:
        return jsonify({
            "status": StatusCode['api_error'],
            "error": str(error)
        })
    finally:
        if db is not None:
            db.close()
    return jsonify(response)

def verifica_funcionario(nome_utilizador):
    query="SELECT utilizador_utilizador_id FROM funcionario WHERE utilizador_utilizador_id = (SELECT utilizador_id FROM utilizador WHERE nome_utilizador = (%s))"
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute(query, (nome_utilizador,))
        result  = cursor.fetchone()
        if result is not None and result[0] is not None:
            return True
        return False
    except (Exception, psycopg2.Error) as error:
        print("Erro ao verificar a existência do usuário:", error)
    finally:
        if connection:
            cursor.close()
            connection.close()

def verifica_medico(nome_utilizador):
    query="SELECT * FROM medico INNER JOIN utilizador ON medico.funcionario_utilizador_utilizador_id = utilizador.utilizador_id WHERE utilizador.nome_utilizador = %s"
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute(query, (nome_utilizador,))
        result  = cursor.fetchone()
        
        if result is not None and result[0] is not None:
            return True
        return False
    except (Exception, psycopg2.Error) as error:
        print("Erro ao verificar a existência do usuário:", error)
    finally:
        if connection:
            cursor.close()
            connection.close()

def verifica_assistente(nome_utilizador):
    query="SELECT utilizador.* FROM utilizador INNER JOIN funcionario ON funcionario.utilizador_utilizador_id = utilizador.utilizador_id WHERE utilizador.nome_utilizador = %s;"
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute(query, (nome_utilizador,))
        result  = cursor.fetchone()
        if result is not None and result[0] is not None:
            return True
        return False
    except (Exception, psycopg2.Error) as error:
        print("Erro ao verificar a existência do usuário:", error)
    finally:
        if connection:
            cursor.close()
            connection.close()

def verifica_paciente_paciente_id(nome_utilizador,paciente_id):
    query="SELECT utilizador_utilizador_id FROM paciente WHERE utilizador_utilizador_id = (SELECT utilizador_id FROM utilizador WHERE nome_utilizador = %s)"
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute(query, (nome_utilizador,))
        id = cursor.fetchone()[0]
        if id != 0:
            if id == int(paciente_id):
                return True
            return False
        return False
    except (Exception, psycopg2.Error) as error:
        print("Erro ao verificar a existência do usuário:", error)
    finally:
        if connection:
            cursor.close()
            connection.close()

def verifica_paciente(nome_utilizador):
    query="SELECT utilizador_utilizador_id FROM paciente WHERE utilizador_utilizador_id = (SELECT utilizador_id FROM utilizador WHERE nome_utilizador = %s)"
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute(query, (nome_utilizador,))
        count = cursor.fetchone()[0]
        return count
    except (Exception, psycopg2.Error) as error:
        print("Erro ao verificar a existência do usuário:", error)
    finally:
        if connection:
            cursor.close()
            connection.close()

def verifica_paciente_id(paciente_id):
    query="SELECT COUNT(*) FROM paciente WHERE utilizador_utilizador_id = %s"
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute(query, (paciente_id,))
        count = cursor.fetchone()[0]
        return count > 0
    except (Exception, psycopg2.Error) as error:
        print("Erro ao verificar a existência do usuário:", error)
    finally:
        if connection:
            cursor.close()
            connection.close()

def verifica_medico_id(medico_id):
    query="SELECT COUNT(*) FROM medico WHERE funcionario_utilizador_utilizador_id = %s"
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute(query, (medico_id,))
        count = cursor.fetchone()[0]
        return count > 0
    except (Exception, psycopg2.Error) as error:
        print("Erro ao verificar a existência do usuário:", error)
    finally:
        if connection:
            cursor.close()
            connection.close()

def verifica_medico_especialidade(medico_id,especialidade):
    query="SELECT COUNT(*) FROM medico WHERE funcionario_utilizador_utilizador_id = %s AND especialidade_medicina_id = (SELECT id FROM especialidade_medicina WHERE nome_especialidade = %s)"
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute(query, (medico_id,especialidade))
        count = cursor.fetchone()[0]
        return count > 0
    except (Exception, psycopg2.Error) as error:
        print("Erro ao verificar a existência do usuário:", error)
    finally:
        if connection:
            cursor.close()
            connection.close()

def verifica_enfermeiro(enfermeiro_id):
    query="SELECT COUNT(*) FROM enfermeiro WHERE funcionario_utilizador_utilizador_id = %s"
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute(query, (enfermeiro_id,))
        count = cursor.fetchone()[0]
        return count > 0
    except (Exception, psycopg2.Error) as error:
        print("Erro ao verificar a existência do usuário:", error)
    finally:
        if connection:
            cursor.close()
            connection.close()

def user_exists(nome_utilizador):
    query = "SELECT COUNT(*) FROM utilizador WHERE nome_utilizador = %s"
    try:
        connection = connect()
        cursor = connection.cursor()
        cursor.execute(query, (nome_utilizador,))
        count = cursor.fetchone()[0]
        return count > 0
    except (Exception, psycopg2.Error) as error:
        print("Erro ao verificar a existência do usuário:", error)
    finally:
        if connection:
            cursor.close()
            connection.close()
            
if __name__ == '__main__':
    host = '127.0.0.1'
    port = 8080
    app.run(host=host, debug=True, threaded=True, port=port)