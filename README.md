# Apple Client Secret API

Apple Login client secret(JWT)를 생성해주는 간단한 REST API입니다.  
`FastAPI + Uvicorn`으로 동작하며, `.p8` 파일과 필요한 값을 multipart form으로 받아 client secret을 반환합니다.

## Requirements

- Python 3.9+

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

기본 주소는 `http://127.0.0.1:8000` 입니다.

## Endpoints

- `GET /health`  
  서버 상태 체크용입니다.

- `POST /client-secret`  
  multipart form으로 `.p8` 파일과 값을 전달하면 client secret(JWT)을 반환합니다.

## Request Example

```bash
curl -X POST http://127.0.0.1:8000/client-secret \
  -F key_id=xx \
  -F team_id=xx \
  -F client_id=com.xx.xx \
  -F exp_days=180 \
  -F p8_file=@/path/to/AuthKey_ABC123DEFG.p8
```

## Response Example

```json
{
  "client_secret": "xxx",
  "exp_days": 180
}
```
