from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="API KRS")
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

@app.get("/matkul")
def daftar_matkul(sks: int | None = None, batas: int = 10):
    hasil = DATA
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return hasil[:batas]

@app.get("/matkul/{kode}")
def detail_matkul(kode: str):
    for m in DATA:
        if m["kode"] == kode:
            return m
    raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")

@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}!"}

class MatkulIn(BaseModel):
    kode: str = Field(pattern= r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)

class MatkulOut(BaseModel):
    kode:str
    nama:str
    sks: int

@app.post("/matkul", status_code = 201)
def tambah_matkul(m: MatkulIn):
    for item in DATA:
        if item["kode"] == m.kode:
            raise HTTPException(status_code=409, detail="kode sudah ada")
    baru = m.model_dump()
    DATA.append(baru)
    return baru

@app.put("/matkul/{kode}")
def ubah_matkul(kode: str, m: MatkulIn):
    for item in DATA:
        if item["kode"] == kode:
            item["nama"] = m.nama
            item["sks"] = m.sks
            return item
    raise HTTPException(status_code=404, detail="Mata Kuliah tidak ditemukan")

@app.delete("/matkul/{kode}", status_code = 204)
def hapus_matkul(kode: str):
    for item in DATA:
        if item["kode"] == kode:
            DATA.remove(item)
            return None
    raise HTTPException(status_code=404, detail="Mata Kuliah tidak ditemukan")

# TODO tingkat 3: CORSMiddleware untuk http://localhost:3000
        