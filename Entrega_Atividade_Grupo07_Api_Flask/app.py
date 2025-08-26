from flask import Flask, jsonify, request

app = Flask(__name__)

banco_de_dados = []

def gerador_de_id():
    return len(banco_de_dados)+1

@app.route('/users', methods=['GET']) #retorna todos usuarios
def get_users():
    dados = banco_de_dados
    return jsonify(dados), 200

@app.route('/users/create', methods=['POST'])
def create_users():

    current_id = gerador_de_id()
    nome = request.args.get('nome')
    email = request.args.get('email')

    usuario_new = {'id' : current_id, 'nome': nome, 'email': email}
    banco_de_dados.append(usuario_new)

    return jsonify({'msg' : f'Usuário {usuario_new["nome"]} cadastrado com sucesso'}), 201



@app.route('/users/delete/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):

    for usuario in banco_de_dados:
        if usuario['id'] == user_id:
            banco_de_dados.pop(usuario)

        else:
            return{'erro': 'usuario não encontrado'}, 404

    
    


if __name__ == '__main__':
    app.run(debug=True)