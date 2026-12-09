import "./globals.css";

export const metadata = {
  title: "Ringkas Pengumuman",
  description: "Ringkas pengumuman ITERA dengan AI",
};

export default function RootLayout({ children }) {
  return (
    <html lang="id">
      <body>{children}</body>
    </html>
  );
}
