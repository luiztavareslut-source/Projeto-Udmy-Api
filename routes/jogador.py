from fastapi import APIRouter
from bson import ObjectId
from fastapi import HTTPException
from bson.errors import InvalidId


jogador_router = APIRouter()

from config.database import conexao
from models.jogador import Jogador
from schemas.jogador import jogadorEntidade, listaJogadoresEntidade


#              get = pra consulta de dados de uma API
    
    
@jogador_router.get("/")
async def inicio():
    return " Bem Vindo ao  FullStack Farm"

# lista jogadores

@jogador_router.get('/jogadores')
async def lista_jogadores():
    return listaJogadoresEntidade(conexao.local.jogador.find())

#detalhes de um jogadoe

@jogador_router.get('/jogadores/{jogador_id}')
def busca_jogador_id(jogador_id):
    return jogadorEntidade(
        conexao.local.jogador.find_one
        (
        {"_id":ObjectId(jogador_id)}
    )
    )

# INSERIR NOVOS JOGADORES
 #              post = para inclusao de dados de uma API 
@jogador_router.post('/jogadores')
async def cadastra_jogadores(jogador: Jogador):
    conexao.local.jogador.insert_one(dict(jogador))
    return listaJogadoresEntidade(conexao.local.jogador.find())


#Atualiza jogador

 #@jogador_router.put('/jogadores/{jogador_id}')
  #async def aatualiza_jogador(jogador_id, jogador: Jogador):
  #  conexao.local.jogador.find_one_and_update(
   #     {
    #        "id":ObjectId(jogador_id)
    #    },
    #    {
    #        "$set":dict(jogador)
    #    }
    #)
   # return jogadorEntidade(
   #     conexao.local.jogador.find_one(
   #         {
   #              "id":ObjectId(jogador_id)
   #         }
            

  #      )
   # )




@jogador_router.put("/{id}")
async def aatualiza_jogador(id: str, jogador: Jogador):
    # 1. Tente converter o ID para ObjectId do MongoDB
    try:
        obj_id = ObjectId(id)
    except Exception:
        raise HTTPException(status_code=400, detail="ID no formato inválido")

    # 2. Execute a atualização (supondo que você use $set)
    conexao.local.jogador.find_one_and_update(
        {"_id": obj_id}, 
        {"$set": dict(jogador)}
    )

    # 3. Busque o item atualizado
    db_item = conexao.local.jogador.find_one({"_id": obj_id})

    # 4. VERIFICAÇÃO CRÍTICA: Se não existir, pare aqui!
    if db_item is None:
     raise HTTPException(status_code=404, detail="Jogador não encontrado")

    # 5. Agora sim, passe para o schema
    return jogadorEntidade(db_item)



#excluir jogador
#@jogador_router.delete('/jogadores/{jogador_id}')
#async def exclui_jogador(jogador_id):
#    return jogadorEntidade(
 #       conexao.local.jogador.find_one_and_delete(
  #        {
  #              "_id":ObjectId(jogador_id)
   #      }
  #     )
  # ) 

@jogador_router.delete('/jogadores/{jogador_id}')
async def exclui_jogador(jogador_id: str):
    print(f"Tentando deletar o ID: {jogador_id}") # Veja isso no terminal
    try:
        resultado = conexao.local.jogador.find_one_and_delete(
            {"_id": ObjectId(jogador_id)}
        )
        if not resultado:
            raise HTTPException(status_code=404, detail="Jogador não existe no banco")
        return {"status": "sucesso"}
    except InvalidId:
        raise HTTPException(status_code=400, detail="ID inválido")