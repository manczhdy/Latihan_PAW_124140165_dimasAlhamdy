import { useEffect, useState } from 'react'
import { KoleksiContext } from './koleksiContext.js'

const API = 'http://localhost:8000'

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([])
  const [kategori, setKategori] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  async function muat() {
    try {
      setLoading(true)
      const [resItem, resKategori] = await Promise.all([
        fetch(`${API}/item`),
        fetch(`${API}/kategori`),
      ])
      if (!resItem.ok || !resKategori.ok) {
        throw new Error(`Gagal memuat data (status ${resItem.status}/${resKategori.status})`)
      }
      const dataItem = await resItem.json()
      const dataKategori = await resKategori.json()

      const namaKategori = new Map(dataKategori.map((k) => [k.id, k.nama]))
      const itemsTampil = dataItem.map((it) => ({
        id: it.id,
        judul: it.judul,
        kategori: namaKategori.get(it.kategori_id) ?? '?',
        kabupaten: it.kabupaten,
        hargaTiket: it.harga_tiket,
        jamBuka: it.jam_buka,
      }))

      setKategori(dataKategori)
      setItems(itemsTampil)
      setError(null)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    muat()
  }, [])

  async function tambah(item) {
    const k = kategori.find((kat) => kat.nama === item.kategori)
    if (!k) throw new Error('Kategori tidak dikenal')
    const res = await fetch(`${API}/item`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        judul: item.judul,
        kategori_id: k.id,
        kabupaten: item.kabupaten,
        harga_tiket: item.hargaTiket,
        jam_buka: item.jamBuka,
      }),
    })
    if (!res.ok) throw new Error(`Gagal menambah item (status ${res.status})`)
    await muat()
  }

  async function hapus(id) {
    const res = await fetch(`${API}/item/${id}`, { method: 'DELETE' })
    if (!res.ok) throw new Error(`Gagal menghapus item (status ${res.status})`)
    await muat()
  }

  return (
    <KoleksiContext.Provider value={{ items, kategori, loading, error, tambah, hapus }}>
      {children}
    </KoleksiContext.Provider>
  )
}
