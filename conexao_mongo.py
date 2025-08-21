import pymongo

conexao_uri = "mongodb:localhost:27017/"
nome_banco_dados = "blog"
collection = "post"

try:
    conexao_mongo = pymongo.MongoClient(conexao_uri)
    banco_dados_mongo = conexao_mongo[nome_banco_dados]
    colecao = banco_dados_mongo[collection]
    resultado = colecao.find()

    for documento in resultado:
        print(documento)
except Exception as e:
    print(f"Erro ao conectar ao MongoDB: {e}")