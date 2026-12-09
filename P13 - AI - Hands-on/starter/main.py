import os
from typing import Literal

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, ValidationError

load_dotenv()
MODE = os.environ.get("LLM_MODE", "tiruan")
app = FastAPI(title="API Ringkas")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])

class TeksIn(BaseModel):
    teks: str = Field(..., min_length=50, max_length=4500)


class Ringkasan(BaseModel):
    poin: list[str] = Field(..., min_length=1, max_length=3)
    kategori: Literal["Akademik", "Kemahasiswaan", "Beasiswa", "Lomba", "Umum"]


SISTEM = (
    "Kamu adalah asisten yang meringkas pengumuman kampus ITERA. "
    "Balas HANYA dengan JSON valid berformat {\"poin\": [\"...\"], \"kategori\": \"...\"} "
    "dengan 1 sampai 3 poin singkat dan kategori dari daftar "
    "[Akademik, Kemahasiswaan, Beasiswa, Lomba, Umum]. "
    "Jangan menulis apa pun selain JSON."
)


async def tanya_llm(sistem: str, isi: str) -> str:
    base_url = os.environ["LLM_BASE_URL"].rstrip("/")
    model = os.environ["LLM_MODEL"]
    api_key = os.environ.get("LLM_API_KEY", "")

    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": sistem},
            {"role": "user", "content": isi},
        ],
    }

    async with httpx.AsyncClient(timeout=60) as client:
        resp = await client.post(
            f"{base_url}/chat/completions", headers=headers, json=payload
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]


@app.post("/ringkas", response_model=Ringkasan)
async def ringkas(body: TeksIn):
    if MODE == "tiruan":
        return Ringkasan(
            poin=["Poin pertama", "Poin kedua"],
            kategori="Umum",
        )

    try:
        keluaran = await tanya_llm(SISTEM, body.teks)
        return Ringkasan.model_validate_json(keluaran)
    except ValidationError:
        raise HTTPException(status_code=502, detail="Respons LLM bukan Ringkasan yang valid")
    except Exception:
        raise HTTPException(status_code=502, detail="Gagal memanggil LLM")
