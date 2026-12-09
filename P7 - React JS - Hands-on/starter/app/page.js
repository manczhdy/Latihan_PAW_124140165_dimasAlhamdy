"use client";

import { useState } from "react";
import KartuMatkul from "../components/KartuMatkul";
import FormTambah from "../components/FormTambah";

const BATAS_SKS = 20 + 6;

export default function Beranda() {
  const [matkul, setMatkul] = useState([]);
  const [status, setStatus] = useState("idle");

  const total = matkul.reduce((jumlah, m) => jumlah + m.sks, 0);

  function ambil() {
    setStatus("memuat");
    fetch("http://localhost:8000/matkul")
      .then((r) => {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      })
      .then((data) => {
        setMatkul(data);
        setStatus("sukses");
      })
      .catch(() => setStatus("gagal"));
  }

  return (
    <main>
      <h1>Mata kuliah</h1>
      <p>
        Total: {total} SKS (batas {BATAS_SKS} SKS)
        {total > BATAS_SKS && <span role="alert"> — melebihi batas!</span>}
      </p>
      <button onClick={ambil} disabled={status === "memuat"}>
        Ambil mata kuliah
      </button>

      {status === "memuat" && <p>Memuat…</p>}
      {status === "gagal" && (
        <p role="alert">Gagal memuat data. Pastikan server FastAPI jalan.</p>
      )}

      {matkul.map((m) => (
        <KartuMatkul key={m.kode} kode={m.kode} nama={m.nama} sks={m.sks} />
      ))}
      <FormTambah onBerhasil={ambil} /> 
    </main>
  );
}