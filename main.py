import time
from typing import Optional

import jwt
from fastapi import FastAPI, HTTPException, File, Form, UploadFile

DEFAULT_EXP_DAYS = 180

app = FastAPI(title="Apple Client Secret API")


def build_client_secret(
    key_id: str,
    team_id: str,
    client_id: str,
    private_key: str,
    exp_days: int,
) -> str:
    now = int(time.time())
    headers = {"alg": "ES256", "kid": key_id}
    payload = {
        "iss": team_id,
        "iat": now,
        "exp": now + (86400 * exp_days),
        "aud": "https://appleid.apple.com",
        "sub": client_id,
    }
    return jwt.encode(payload, private_key, algorithm="ES256", headers=headers)


@app.get("/health")
def health() -> dict:
    return {"ok": True}


@app.post("/client-secret")
async def create_client_secret(
    key_id: str = Form(...),
    team_id: str = Form(...),
    client_id: str = Form(...),
    p8_file: UploadFile = File(...),
    exp_days: int = Form(DEFAULT_EXP_DAYS),
) -> dict:
    if exp_days < 1 or exp_days > 180:
        raise HTTPException(status_code=400, detail="exp_days must be between 1 and 180")

    try:
        p8_content = (await p8_file.read()).decode("utf-8")
    except UnicodeDecodeError as exc:
        raise HTTPException(status_code=400, detail="p8_file must be a valid UTF-8 text file") from exc

    client_secret = build_client_secret(key_id, team_id, client_id, p8_content, exp_days)
    return {"client_secret": client_secret, "exp_days": exp_days}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=False,
    )
