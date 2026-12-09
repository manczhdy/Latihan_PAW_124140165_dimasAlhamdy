import styles from "./kartu.module.css";

export default function KartuMatkul({ kode, nama, sks }) {
  return (
    <article className={styles.kartu}>
      <h2>{nama}</h2>
      <p>{kode}</p>
      <p>{sks} SKS</p>
    </article>
  );
}