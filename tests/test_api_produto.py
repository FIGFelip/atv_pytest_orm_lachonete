from domain.produto import Produto
from api.routes.produtos import alterar_valor

#async def cria_produto_valido():
#    p = Produto(codigo=1, valor=20.5, tipo=1, desconto_percentual=20.0)

async def test_get_produto_inexistente(client):
    response = await client.get(f"/produtos/{999}")
    assert response.status_code == 404

async def test_atualiza_valor_produto(client):
    post_response = await client.post("/produtos", json={"codigo":1, "valor":20.5, "tipo":1, "desconto_percentual":20.0})
    assert post_response.status_code == 200

    put_response = await client.put("/produtos/1/valor", json={
        "novo_valor":50.5
    })
    assert put_response.status_code==200
    assert put_response.json()== {"alterou": True}

    get_response = await client.get("/produtos/1")
    assert get_response.status_code == 200
    assert get_response.json()["valor"] == 50.5



# exemplo:
# python
# async def test_post_e_get_cliente(client):
#    response = await client.post("/clientes", json={"cpf": "111", "nome": "X"})
#    assert response.status_code == 200

#LEMBRAR: Não usar 'with pytest.raises()' em testes de api

