from pymongo import MongoClient


conexao = MongoClient('mongodb://localhost:27017')


banco_do_sistema = conexao["dbPython"]aa

collection_alunos = banco_do_sistema["alunos"]

# aluno1 = {
#     "nome":"Lucas",
#     "sobrenome":"José",
#     "idade":35,
#     "media":7.1
# }

# aluno2 = {
#     "nome":"Kelly",
#     "sobrenome":"Key",
#     "idade":30,
#     "media":5.1
# }




# # collection_alunos.insert_one(aluno1)


# # print(collection_alunos.insert_one(aluno2).inserted_id)

# # for doc in collection_alunos.find():
# #     for k,v in doc.items():
# #         print(f"{k} : {v}")
        

# filtro_atualiza = {
#     "$set":{"escola":"tech"}
# }        

# atualizacao = collection_alunos.update_many({},filtro_atualiza)



# print(f"Documentos atualizados: {atualizacao.modified_count}")



nome_aluno = input("Digite nome de aluno que será excluido: ")

filtro_delete = {
    "nome":nome_aluno
}

delete = collection_alunos.delete_one(filtro_delete)

if delete.deleted_count >0:
    print(f"Alunos deletados: {delete.deleted_count}")
else:
    print("Nenhum foi deletado")