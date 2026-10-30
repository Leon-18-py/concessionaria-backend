# Concessionária — Flask + PostgreSQL + SQLAlchemy

## Arquitetura
```
app/
├── controllers/   # rotas (Blueprints) — só recebem/devolvem HTTP
├── services/      # regras de negócio e validações
├── repositories/  # acesso ao banco (Flask-SQLAlchemy)
├── models/        # tabelas
└── utils/         # validators, exceptions, decorator login_required
```
Fluxo: `controller → service → repository → PostgreSQL`.

## Autenticação (sem flask-login / session)
Login retorna um **token assinado** (itsdangerous, já incluso no Flask).
Todas as rotas, exceto `/auth/login`, exigem `Authorization: Bearer <token>`.

## Como rodar
```bash
python -m venv venv && source venv/bin/activate   
pip install -r requirements.txt
cp .env .env                             
flask --app run criar-funcionario admin 1234
python run.py
```
As tabelas são criadas automaticamente na inicialização.

## Rotas
| Método | Rota | Descrição |
|---|---|---|
| POST | /auth/login | `{login, senha}` → token |
| POST | /clientes | `{nome, email, telefone}` |
| GET | /clientes, /clientes/<id> | listar / buscar |
| PUT | /clientes/<id> | atualizar |
| DELETE | /clientes/<id> | remover |
| POST | /veiculos | `{marca, modelo, ano, placa, preco}` |
| GET | /veiculos | todos |
| GET | /veiculos/disponiveis?marca=&modelo= | busca entre disponíveis |
| PATCH | /veiculos/<placa> | `{preco}` e/ou `{disponivel}` |
| DELETE | /veiculos/<placa> | remover |
| POST | /vendas | `{placa, cliente_id, forma_pagamento, valor_venda?, data_venda?}` |
| GET | /vendas | histórico |

Formas de pagamento: dinheiro, pix, cartao_credito, cartao_debito, financiamento, boleto.

## Exemplos (curl)
```bash
TOKEN=$(curl -s -X POST localhost:5000/auth/login -H "Content-Type: application/json" \
  -d '{"login":"admin","senha":"123456"}' | python -c "import sys,json;print(json.load(sys.stdin)['token'])")

curl -X POST localhost:5000/clientes -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"nome":"Maria","email":"maria@email.com","telefone":"(88) 99999-1234"}'

curl -X POST localhost:5000/veiculos -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"marca":"Fiat","modelo":"Uno","ano":2020,"placa":"ABC1D23","preco":35000}'

curl -X POST localhost:5000/vendas -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"placa":"ABC1D23","cliente_id":1,"forma_pagamento":"pix"}'
```
