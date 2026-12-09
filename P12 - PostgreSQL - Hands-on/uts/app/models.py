from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Kategori(Base):
    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nama: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)


class Item(Base):
    __tablename__ = "item"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    judul: Mapped[str] = mapped_column(String(100), nullable=False)
    kategori_id: Mapped[int] = mapped_column(
        ForeignKey("kategori.id", ondelete="CASCADE"), nullable=False
    )
    kabupaten: Mapped[str] = mapped_column(String(50), nullable=False)
    harga_tiket: Mapped[str] = mapped_column(String(50), nullable=False)
    jam_buka: Mapped[str] = mapped_column(String(100), nullable=False)
