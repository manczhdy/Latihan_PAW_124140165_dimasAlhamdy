from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    m = Matkul(kode="IF25-22099", nama="Algoritma dan Struktur Data", sks=3)
    db.add(m)
    db.commit()
    print("Mata kuliah ditambahkan:", m.kode, "-", m.nama)