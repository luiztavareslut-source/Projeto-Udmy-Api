def jogadorEntidade(db_item) -> dict: 
    return{
        "id":str(db_item['_id']),
       "nome": db_item.get('jogador_nome', 'nome nao encontrado'),
        "idade":db_item.get('jogador_idade','idade nao encontrada'),
        "time":db_item.get('jogador_time','time nao encontrado'),
    }
def listaJogadoresEntidade(cursor) -> list:
    lista_jogadores = []
    for item in cursor:
        print(item) # Isso mostrará as chaves reais no terminal
        lista_jogadores.append(jogadorEntidade(item))
    return lista_jogadores

#def listaJogadoresEntidade(db_item_lista) -> list:
 #   lista_jogadores = []
  #  for item in db_item_lista:
   #   lista_jogadores.append(jogadorEntidade(item))
    #return lista_jogadores

    #   def jogadorEntidade(db_item) -> dict:
    #return {
     #   "id": str(db_item["_id"]),
      #  # Troque db_item['jogador_nome'] por:
       # "nome": db_item.get('jogador_nome', 'Nome não cadastrado'),
        #"email": db_item.get('email', 'Sem email')