from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    m = Matkul(kode="IF25-22088", nama="Pengenalan Prodi", sks=2)
    db.add(m)
    db.commit()
    print("Mata kuliah ditambahkan:", m.kode, "-", m.nama)