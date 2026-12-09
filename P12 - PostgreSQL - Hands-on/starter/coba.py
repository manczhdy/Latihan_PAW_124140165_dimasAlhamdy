from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    matkul = db.execute(
        select(Matkul)
        .where(Matkul.sks == 3)
        .order_by(Matkul.nama)
    ).scalars().all()

    for m in matkul:
        print(m.kode, "-", m.nama, "-", m.sks)