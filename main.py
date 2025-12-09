from flask import Flask, request, jsonify, make_response
from db import conectar

app = Flask(__name__)

# ✅ GET - Listar todos
@app.route('/carros', methods=['GET'])
def get_carros():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM carros")
    carros = cursor.fetchall()

    conn.close()
    return make_response(jsonify(carros))

# ✅ GET - Buscar por ID
@app.route('/carros/<int:id>', methods=['GET'])
def get_carro(id):
    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM carros WHERE id = %s", (id,))
    carro = cursor.fetchone()

    conn.close()

    if carro:
        return jsonify(carro)
    return make_response(jsonify({"erro": "Carro não encontrado"}), 404)

# ✅ POST - Criar
@app.route('/carros', methods=['POST'])
def create_carro():
    dados = request.json

    conn = conectar()
    cursor = conn.cursor()

    sql = "INSERT INTO carros (marca, modelo, ano) VALUES (%s, %s, %s)"
    valores = (dados['marca'], dados['modelo'], dados['ano'])

    cursor.execute(sql, valores)
    conn.commit()
    conn.close()

    return make_response(jsonify({"mensagem": "Carro cadastrado"}), 201)

# ✅ PUT - Atualizar completo
@app.route('/carros/<int:id>', methods=['PUT'])
def update_carro(id):
    dados = request.json

    conn = conectar()
    cursor = conn.cursor()

    sql = "UPDATE carros SET marca=%s, modelo=%s, ano=%s WHERE id=%s"
    valores = (dados['marca'], dados['modelo'], dados['ano'], id)

    cursor.execute(sql, valores)
    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return make_response(jsonify({"erro": "Carro não encontrado"}), 404)

    return jsonify({"mensagem": "Carro atualizado"})

# ✅ PATCH - Atualização parcial
@app.route('/carros/<int:id>', methods=['PATCH'])
def patch_carro(id):
    dados = request.json
    campos = []
    valores = []

    for chave, valor in dados.items():
        campos.append(f"{chave}=%s")
        valores.append(valor)

    valores.append(id)

    sql = f"UPDATE carros SET {', '.join(campos)} WHERE id=%s"

    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(sql, valores)
    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return make_response(jsonify({"erro": "Carro não encontrado"}), 404)

    return jsonify({"mensagem": "Carro atualizado parcialmente"})

# ✅ DELETE - Remover
@app.route('/carros/<int:id>', methods=['DELETE'])
def delete_carro(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM carros WHERE id=%s", (id,))
    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return make_response(jsonify({"erro": "Carro não encontrado"}), 404)

    return jsonify({"mensagem": "Carro removido"})

# ✅ Inicializar
if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)