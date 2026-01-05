# Guia de Testes da API REST

Este documento contém exemplos práticos de como testar a API REST do Sistema de Gerenciamento de Projetos.

## 🚀 Iniciando

### 1. Popular o banco de dados

```bash
python manage.py shell < populate_db.py
```

### 2. Iniciar o servidor

```bash
python manage.py runserver
```

## 🔑 Autenticação JWT

### Obter Token

```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "joao.silva", "password": "senha123"}'
```

**Resposta:**
```json
{
  "access": "eyJ0eXAiOiJKV1Qi...",
  "refresh": "eyJ0eXAiOiJKV1Qi..."
}
```

**💡 Dica:** Salve o token `access` em uma variável:
```bash
TOKEN="seu_token_aqui"
```

### Renovar Token

```bash
curl -X POST http://127.0.0.1:8000/api/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh": "seu_refresh_token"}'
```

## 📋 Endpoints da API

### 1. Status da API

Verificar se a API está funcionando (sem autenticação necessária):

```bash
curl -X GET http://127.0.0.1:8000/api/
```

**Resposta:**
```json
{
  "status": "API funcionando!",
  "version": "1.0",
  "endpoints": {
    "projects": "/api/projects/",
    "token": "/api/token/",
    "token_refresh": "/api/token/refresh/"
  }
}
```

### 2. Listar Projetos (GET)

```bash
curl -X GET http://127.0.0.1:8000/api/projects/ \
  -H "Authorization: Bearer $TOKEN"
```

**Resposta:**
```json
[
  {
    "id": 1,
    "name": "Sistema de Vendas Online",
    "description": "Desenvolvimento de uma plataforma...",
    "status": "EM_ANDAMENTO",
    "start_date": "2026-01-01",
    "end_date": "2026-06-30",
    "collaborators": [
      {
        "id": 1,
        "username": "joao.silva",
        "first_name": "João",
        "last_name": "Silva",
        "email": "joao@example.com"
      }
    ],
    "tasks_count": 4,
    "created_at": "2026-01-02T...",
    "updated_at": "2026-01-02T..."
  }
]
```

### 3. Criar Projeto (POST)

```bash
curl -X POST http://127.0.0.1:8000/api/projects/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Novo Projeto via API",
    "description": "Projeto criado através da API REST",
    "status": "PLANEJAMENTO",
    "start_date": "2026-02-01",
    "end_date": "2026-12-31"
  }'
```

**Com colaboradores:**
```bash
curl -X POST http://127.0.0.1:8000/api/projects/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Projeto com Colaboradores",
    "description": "Incluindo colaboradores na criação",
    "status": "PLANEJAMENTO",
    "start_date": "2026-03-01",
    "collaborator_ids": [1, 2]
  }'
```

### 4. Visualizar Projeto Específico (GET)

```bash
curl -X GET http://127.0.0.1:8000/api/projects/1/ \
  -H "Authorization: Bearer $TOKEN"
```

### 5. Atualizar Projeto (PUT)

Atualização completa:

```bash
curl -X PUT http://127.0.0.1:8000/api/projects/1/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Sistema de Vendas Online - Atualizado",
    "description": "Descrição atualizada",
    "status": "CONCLUIDO",
    "start_date": "2026-01-01",
    "end_date": "2026-06-30"
  }'
```

Atualização parcial (PATCH):

```bash
curl -X PATCH http://127.0.0.1:8000/api/projects/1/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "CONCLUIDO"
  }'
```

### 6. Deletar Projeto (DELETE)

```bash
curl -X DELETE http://127.0.0.1:8000/api/projects/5/ \
  -H "Authorization: Bearer $TOKEN"
```

## 🧪 Testando com HTTPie

HTTPie é uma alternativa mais amigável ao curl:

```bash
pip install httpie
```

### Exemplos com HTTPie:

**Obter token:**
```bash
http POST http://127.0.0.1:8000/api/token/ \
  username=joao.silva password=senha123
```

**Listar projetos:**
```bash
http GET http://127.0.0.1:8000/api/projects/ \
  "Authorization: Bearer $TOKEN"
```

**Criar projeto:**
```bash
http POST http://127.0.0.1:8000/api/projects/ \
  "Authorization: Bearer $TOKEN" \
  name="Novo Projeto" \
  description="Descrição" \
  status="PLANEJAMENTO" \
  start_date="2026-02-01"
```

## 🎯 Testando com Postman

### Configuração Inicial:

1. **Criar Collection**: "Project Manager API"

2. **Configurar Variável de Ambiente:**
   - `base_url`: `http://127.0.0.1:8000`
   - `token`: (será preenchido automaticamente)

### Request 1: Obter Token

- **Method:** POST
- **URL:** `{{base_url}}/api/token/`
- **Body (JSON):**
```json
{
  "username": "joao.silva",
  "password": "senha123"
}
```

- **Tests (para salvar token):**
```javascript
if (pm.response.code === 200) {
    var jsonData = pm.response.json();
    pm.environment.set("token", jsonData.access);
}
```

### Request 2: Listar Projetos

- **Method:** GET
- **URL:** `{{base_url}}/api/projects/`
- **Headers:**
  - `Authorization`: `Bearer {{token}}`

### Request 3: Criar Projeto

- **Method:** POST
- **URL:** `{{base_url}}/api/projects/`
- **Headers:**
  - `Authorization`: `Bearer {{token}}`
  - `Content-Type`: `application/json`
- **Body (JSON):**
```json
{
  "name": "Projeto Postman",
  "description": "Criado via Postman",
  "status": "PLANEJAMENTO",
  "start_date": "2026-02-01"
}
```

## 🔒 Códigos de Status HTTP

| Código | Significado | Quando ocorre |
|--------|-------------|---------------|
| 200 | OK | Requisição bem-sucedida |
| 201 | Created | Recurso criado com sucesso |
| 204 | No Content | Deleção bem-sucedida |
| 400 | Bad Request | Dados inválidos |
| 401 | Unauthorized | Token ausente ou inválido |
| 403 | Forbidden | Sem permissão |
| 404 | Not Found | Recurso não encontrado |
| 500 | Internal Server Error | Erro no servidor |

## 📝 Campos Obrigatórios

### Criar Projeto:
- ✅ `name` (string)
- ✅ `description` (string)
- ✅ `start_date` (date: YYYY-MM-DD)
- ⚪ `status` (string, default: "PLANEJAMENTO")
- ⚪ `end_date` (date)
- ⚪ `collaborator_ids` (array de integers)

### Status Válidos:
- `PLANEJAMENTO`
- `EM_ANDAMENTO`
- `CONCLUIDO`
- `CANCELADO`

## 🚫 Erros Comuns

### 1. Token Expirado
**Erro:**
```json
{
  "detail": "Given token not valid for any token type",
  "code": "token_not_valid"
}
```
**Solução:** Obter novo token ou usar refresh token

### 2. Token Ausente
**Erro:**
```json
{
  "detail": "Authentication credentials were not provided."
}
```
**Solução:** Adicionar header `Authorization: Bearer TOKEN`

### 3. Dados Inválidos
**Erro:**
```json
{
  "start_date": ["Este campo é obrigatório."]
}
```
**Solução:** Verificar campos obrigatórios

### 4. Formato de Data Inválido
**Erro:**
```json
{
  "start_date": ["Date has wrong format. Use one of these formats instead: YYYY-MM-DD."]
}
```
**Solução:** Usar formato YYYY-MM-DD (ex: 2026-01-15)

## 📊 Exemplo Completo de Fluxo

```bash
# 1. Obter token
TOKEN=$(curl -s -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"joao.silva","password":"senha123"}' \
  | grep -o '"access":"[^"]*' | sed 's/"access":"//')

# 2. Verificar API
curl -X GET http://127.0.0.1:8000/api/

# 3. Listar projetos
curl -X GET http://127.0.0.1:8000/api/projects/ \
  -H "Authorization: Bearer $TOKEN"

# 4. Criar novo projeto
curl -X POST http://127.0.0.1:8000/api/projects/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Projeto Teste API",
    "description": "Testando a API REST",
    "status": "PLANEJAMENTO",
    "start_date": "2026-02-15"
  }'

# 5. Atualizar projeto (ID 5)
curl -X PATCH http://127.0.0.1:8000/api/projects/5/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"status": "EM_ANDAMENTO"}'
```

## 💡 Dicas Finais

1. **Use variáveis de ambiente** para o token
2. **Teste primeiro sem autenticação** no endpoint `/api/` para verificar se a API está funcionando
3. **Verifique o código de status** para entender o resultado
4. **Leia as mensagens de erro** - elas são descritivas
5. **Use ferramentas gráficas** (Postman, Insomnia) para facilitar o desenvolvimento
6. **Renove o token** quando expirar (60 minutos de validade)

---

**📚 Documentação Adicional:**
- Django REST Framework: https://www.django-rest-framework.org/
- Simple JWT: https://django-rest-framework-simplejwt.readthedocs.io/
