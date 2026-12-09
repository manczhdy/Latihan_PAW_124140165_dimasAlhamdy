"use client";

import { useRef, useState } from "react";

const API = "http://localhost:8000";

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [loading, setLoading] = useState(false);
  const [galat, setGalat] = useState("");
  const [kategori, setKategori] = useState("");
  const [poin, setPoin] = useState("");
  const [selesai, setSelesai] = useState(false);
  const controllerRef = useRef(null);

  async function handleRingkas() {
    const controller = new AbortController();
    controllerRef.current = controller;

    setLoading(true);
    setGalat("");
    setSelesai(false);

    try {
      const resp = await fetch(`${API}/ringkas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: controller.signal,
      });

      if (resp.status === 502) {
        setGalat("Gagal memanggil model (502). Coba lagi.");
        return;
      }

      if (!resp.ok) {
        let pesan = `Permintaan gagal (${resp.status}).`;
        try {
          const data = await resp.json();
          if (data && data.detail) {
            pesan = typeof data.detail === "string"
              ? data.detail
              : JSON.stringify(data.detail);
          }
        } catch {
          // body bukan JSON, biarkan pesan default
        }
        setGalat(pesan);
        return;
      }

      const data = await resp.json();
      setKategori(data.kategori || "");
      setPoin((data.poin || []).join("\n"));
      setSelesai(true);
    } catch (err) {
      if (err.name === "AbortError") {
        setGalat("Dibatalkan.");
      } else {
        setGalat("Terjadi kesalahan jaringan. Periksa server atau koneksi Anda.");
      }
    } finally {
      setLoading(false);
      controllerRef.current = null;
    }
  }

  function handleBatal() {
    controllerRef.current?.abort();
  }

  return (
    <main>
      <h1>Ringkas pengumuman</h1>

      <textarea
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        rows={8}
        placeholder="Tempel pengumuman di sini (minimal 50 karakter)…"
      />

      <div>
        <button onClick={handleRingkas} disabled={loading}>
          Ringkas
        </button>
        <button onClick={handleBatal} disabled={!loading}>
          Batal
        </button>
      </div>

      {loading && <p>Memuat… (sekitar 30 detik)</p>}

      {galat && <p style={{ color: "red" }}>{galat}</p>}

      {selesai && (
        <section>
          <p>
            <strong>Dibuat AI</strong>
          </p>
          <p>
            Kategori: <strong>{kategori}</strong>
          </p>
          <label>
            Poin (satu per baris, bisa diedit):
            <textarea
              value={poin}
              onChange={(e) => setPoin(e.target.value)}
              rows={4}
            />
          </label>
        </section>
      )}
    </main>
  );
}
