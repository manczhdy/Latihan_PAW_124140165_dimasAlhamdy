from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import get_db
from .models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


class MatkulOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    kode: str
    nama: str
    sks: int


@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(db: Session = Depends(get_db)):
    return db.execute(select(Matkul)).scalars().all()


@app.post("/matkul", status_code=201, response_model=MatkulOut)
def tambah_matkul(m: MatkulIn, db: Session = Depends(get_db)):
    ada = db.execute(select(Matkul).where(Matkul.kode == m.kode)).scalar_one_or_none()
    if ada:
        raise HTTPException(status_code=409, detail="kode sudah ada")
    baru = Matkul(kode=m.kode, nama=m.nama, sks=m.sks)
    db.add(baru)
    db.commit()
    db.refresh(baru)
    return baru