from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import get_db
from .models import Item, Kategori

app = FastAPI(title="API Destinasi Wisata Lampung")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ItemIn(BaseModel):
    judul: str = Field(min_length=3)
    kategori_id: int
    kabupaten: str
    harga_tiket: str
    jam_buka: str


class ItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    judul: str
    kategori_id: int
    kabupaten: str
    harga_tiket: str
    jam_buka: str


class KategoriOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nama: str


@app.get("/kategori", response_model=list[KategoriOut])
def daftar_kategori(db: Session = Depends(get_db)):
    return db.execute(select(Kategori)).scalars().all()


@app.get("/item", response_model=list[ItemOut])
def daftar_item(db: Session = Depends(get_db)):
    return db.execute(select(Item)).scalars().all()


@app.post("/item", status_code=201, response_model=ItemOut)
def tambah_item(m: ItemIn, db: Session = Depends(get_db)):
    if db.get(Kategori, m.kategori_id) is None:
        raise HTTPException(status_code=404, detail="kategori tidak ditemukan")
    baru = Item(**m.model_dump())
    db.add(baru)
    db.commit()
    db.refresh(baru)
    return baru


@app.put("/item/{item_id}", response_model=ItemOut)
def ubah_item(item_id: int, m: ItemIn, db: Session = Depends(get_db)):
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="item tidak ditemukan")
    if db.get(Kategori, m.kategori_id) is None:
        raise HTTPException(status_code=404, detail="kategori tidak ditemukan")
    for field, value in m.model_dump().items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


@app.delete("/item/{item_id}", status_code=204)
def hapus_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="item tidak ditemukan")
    db.delete(item)
    db.commit()
    return None
