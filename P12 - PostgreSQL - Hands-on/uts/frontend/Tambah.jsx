import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import useKoleksi from '../hooks/useKoleksi.js'
import './Tambah.css'

const AWAL = { judul: '', kategori: '', kabupaten: '', hargaTiket: '', jamBuka: '' }

export default function Tambah() {
  const { tambah, kategori } = useKoleksi()
  const navigate = useNavigate()
  const [form, setForm] = useState(AWAL)
  const [galat, setGalat] = useState('')

  const ubah = (e) => setForm({ ...form, [e.target.name]: e.target.value })

  const simpan = async (e) => {
    e.preventDefault()
    if (form.judul.trim().length < 3) {
      setGalat('Judul wajib diisi, minimal 3 karakter.')
      return
    }
    try {
      await tambah({ ...form, judul: form.judul.trim() })
      navigate('/koleksi')
    } catch (err) {
      setGalat(err.message)
    }
  }

  return (
    <form className="formulir" onSubmit={simpan} noValidate>
      <h1>Tambah Tugas</h1>

      <label htmlFor="judul">Judul</label>
      <input id="judul" name="judul" value={form.judul} onChange={ubah} />
      {galat && <p role="alert">{galat}</p>}

      <label htmlFor="kategori">Kategori</label>
      <select id="kategori" name="kategori" value={form.kategori} onChange={ubah}>
        <option value="" disabled>
          Pilih kategori
        </option>
        {kategori.map((k) => (
          <option key={k.id} value={k.nama}>
            {k.nama}
          </option>
        ))}
      </select>

      <label htmlFor="kabupaten">kabupaten</label>
      <select id="kabupaten" name="kabupaten" value={form.kabupaten} onChange={ubah}>
        <option>Pesawaran</option>
        <option>Lampung Selatan</option>
        <option>Bandar Lampung</option>
      </select>

      <label htmlFor="hargaTiket">Harga Tiket Masuk (Rp) </label>
      <input id="hargaTiket" name="hargaTiket" type="number" min="0" value={form.hargaTiket} onChange={ubah} />

      <label htmlFor="jamBuka">Jam Buka</label>
      <input id="jamBuka" name="jamBuka" value={form.jamBuka} onChange={ubah} required />

      <button type="submit">Simpan</button>
    </form>
  )
}
