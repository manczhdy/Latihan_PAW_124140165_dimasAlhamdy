CREATE DATABASE krs_124140165;

----

INSERT INTO mahasiswa (nim, nama) VALUES ('124140165', 'Dimas Alhamdy')
INSERT INTO krs (mahasiswa_id, matkul_id, semester) VALUES (4, 1, 5), (4, 2, 5), (4, 4, 5);

------------

SELECT m.nim, m.nama AS nama_mahasiswa, mk.kode, mk.nama AS nama_matkul, mk.sks, k.semester FROM krs k JOIN mahasiswa m ON k.mahasiswa_id = m.id JOIN matkul mk ON k.matkul_id = mk.id WHERE k.semester = 3 ORDER BY m.nim, mk.kode;

-------------

SELECT m.nim, m.nama AS mahasiswa, SUM(mk.sks) AS total_sks FROM krs k JOIN mahasiswa m ON k.mahasiswa_id = m.id JOIN matkul mk ON k.matkul_id = mk.id GROUP BY m.id, m.nim, m.nama HAVING SUM(mk.sks) > 6 ORDER BY total_sks DESC;

-------------

