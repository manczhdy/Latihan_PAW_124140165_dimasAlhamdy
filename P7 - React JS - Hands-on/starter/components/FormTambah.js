"use client";

import { useState } from "react";

export default function FormTambah({ onBerhasil }) {
  const [kode, setKode] = useState("");
  const [nama, setNama] = useState("");
  const [sks, setSks] = useState("");
  const [errors, setErrors] = useState({});
  const [pesan, setPesan] = useState("");

  async function kirim(e) {
    e.preventDefault();
    setErrors({});
    setPesan("");

    const res = await fetch("http://localhost:8000/matkul", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ kode, nama, sks: Number(sks) }),
    });

    if (res.status === 201) {
      setPesan("Mata kuliah berhasil ditambahkan");
      setKode("");
      setNama("");
      setSks("");
      if (onBerhasil) onBerhasil();
    } else if (res.status === 409) {
      setErrors({ kode: "Kode sudah ada" });
    } else if (res.status === 422) {
      const data = await res.json();
      const baru = {};
      for (const item of data.detail) {
        const field = item.loc[1];      // "kode" | "nama" | "sks"
        if (field) baru[field] = item.msg;
      }
      setErrors(baru);
    } else {
      setPesan("Gagal: HTTP " + res.status);
    }
  }

  return (
    <form onSubmit={kirim}>
      <div>
        <label>Kode</label>
        <input value={kode} onChange={(e) => setKode(e.target.value)} />
        {errors.kode && <p role="alert">{errors.kode}</p>}
      </div>

      <div>
        <label>Nama</label>
        <input value={nama} onChange={(e) => setNama(e.target.value)} />
        {errors.nama && <p role="alert">{errors.nama}</p>}
      </div>

      <div>
        <label>SKS</label>
        <input type="number" value={sks} onChange={(e) => setSks(e.target.value)} />
        {errors.sks && <p role="alert">{errors.sks}</p>}
      </div>

      <button type="submit">Tambah mata kuliah</button>

      {pesan && <p>{pesan}</p>}
    </form>
  );
}