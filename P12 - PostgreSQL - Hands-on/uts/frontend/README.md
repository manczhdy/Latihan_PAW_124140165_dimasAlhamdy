# Frontend UTS → fetch ke API (bukan localStorage)

Berkas referensi untuk mengganti penyimpanan localStorage di repo `uts-paw`
menjadi pemanggilan API FastAPI (`http://localhost:8000`).

## Berkas yang diganti (salin ke repo `uts-paw`)
| Berkas referensi ini | Salin ke |
|---|---|
| `koleksiProvider.jsx` | `app/src/context/koleksiProvider.jsx` |
| `Tambah.jsx` | `app/src/pages/Tambah.jsx` |
| `Detail.jsx` | `app/src/pages/Detail.jsx` |

## Berkas yang bisa dihapus
- `app/src/hooks/useLocalStorage.js` (tidak dipakai lagi).

## Pemetaan field (frontend ↔ API)
| Frontend (camelCase) | API (snake_case) |
|---|---|
| `kategori` (string nama) | `kategori_id` (integer FK) |
| `hargaTiket` | `harga_tiket` |
| `jamBuka` | `jam_buka` |

`koleksiProvider` memuat `GET /item` dan `GET /kategori`, lalu memetakan
`kategori_id` → nama kategori supaya komponen lain tidak perlu diubah.

## Catatan
- Pastikan server FastAPI jalan di `http://localhost:8000` (endpoint `/item`
  dan `/kategori`). CORS API sudah `allow_origins=["*"]`.
- Nama kategori di tabel `kategori` harus cocok dengan yang dipilih form
  Tambah (dropdown sekarang diambil dari `GET /kategori`).
- Kalau dideploy ke GitHub Pages, ganti konstanta `API` di `koleksiProvider.jsx`
  ke URL backend yang dideploy.
