# Desafio Python - Desenvolvedor Sênior FIDC 

## Como subir localmente

Pré-requisitos:
- Docker e Docker Compose instalados

Suba o ambiente:

```bash
docker compose down -v
docker compose up --build
```

Serviços expostos:

* API: [http://localhost:5000](http://localhost:5000)
* MinIO Console: [http://localhost:9001](http://localhost:9001) (user: `minio`, pass: `minio123`)

---

## Endpoints principais

### 1) Processar operações (assíncrono)

**POST** `/v1/operations/process`

```json
{
  "fidc_id": "FIDC1",
  "operations": [
    {
      "id": "op1",
      "asset_code": "PETR4",
      "operation_type": "BUY",
      "quantity": 10,
      "operation_date": "2025-09-05"
    }
  ]
}
```

**Resposta – 202 Accepted**

```json
{
  "job_id": "5e3a1555-9388-4be5-be95-caeac0dc9675"
}
```

---

### 2) Consultar status do job

**GET** `/v1/jobs/{job_id}/status`

**Resposta – 200 OK**

```json
{
  "job_id": "5e3a1555-9388-4be5-be95-caeac0dc9675",
  "status": "QUEUED|PROCESSING|COMPLETED|FAILED",
  "total_operations": 1,
  "processed": 1,
  "failed": 0,
  "estimated_completion": "2025-09-05T10:20:30Z"
}
```

---

### 3) Exportar operações

**POST** `/v1/operations/export`

```json
{
  "fidc_id": "FIDC1",
  "date_from": "2024-09-04",
  "date_to": "2026-09-04"
}
```

**Resposta – 202 Accepted**

```json
{
  "location": "s3://fidc-bucket/FIDC1/2024-09-04_to_2026-09-04.json"
}
```

---

## Testes

Testes implementados com **pytest**:

* Cálculo de operações (BUY/SELL)
* Rate-limit do mock de preços (10 req/min -> HTTP 429)

Rodando os testes:

```bash
pytest -q
```

---

## ⚙️ Variáveis de ambiente

| Variável | Padrão | Descrição |
|---------|--------|-----------|
| `CONFIG_ENVIRONMENT` | `"DEV"` | Ambiente da aplicação (`DEV`, `PROD`, etc.) |
| `CONFIG_FLASK_HOST` | `"0.0.0.0"` | Host para o Flask |
| `CONFIG_FLASK_PORT` | `5000` | Porta para o Flask |
| `CONFIG_FLASK_DEBUG` | `True` | Ativa o modo debug |
| `CONFIG_LOG_LEVEL` | `"DEBUG"` | Nível de log (`DEBUG`, `INFO`, `WARNING`, `ERROR`) |
| `CONFIG_LOG_JSON_FORMAT` | `False` | Se os logs devem ser em formato JSON |
| `CONFIG_LOG_STREAM` | `True` | Se os logs devem ser enviados para `stdout` |
| `CONFIG_LOG_FILENAME` | `"fidc-challenge.log"` | Nome do arquivo de log (ou `None` para desabilitar arquivo) |
| `CONFIG_LOG_INCLUDE_STACK` | `False` | Inclui stack trace nos logs de erro |
| `CONFIG_DATABASE_URL` | `"sqlite:///./fidc.db"` | URL de conexão ao banco de dados |
| `CONFIG_PRICE_API_URL` | `http://localhost:5000/v1/mock` | Endpoint do mock de preços |
| `CONFIG_CELERY_BROKER_URL` | `"redis://localhost:6379/0"` | URL do broker do Celery |
| `CONFIG_CELERY_RESULT_BACKEND` | `"redis://localhost:6379/1"` | Backend de resultados do Celery |
| `CONFIG_EXPORT_DIR` | `"exports/"` | Diretório de exportação local (usado se S3 não configurado) |
| `CONFIG_S3_ENDPOINT_URL` | *(opcional)* | Endpoint do MinIO/S3 (ex: `http://minio:9000`) |
| `CONFIG_S3_ACCESS_KEY` | *(opcional)* | Access key do S3 |
| `CONFIG_S3_SECRET_KEY` | *(opcional)* | Secret key do S3 |
| `CONFIG_S3_BUCKET` | *(opcional)* | Nome do bucket usado para exportações |