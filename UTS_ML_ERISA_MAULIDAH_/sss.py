import pandas as pd
import re
import os

#  Cek file dan baca dataset

input_file = "news.csv"
output_file = "news_clean.csv"

if not os.path.exists(input_file):
    raise FileNotFoundError(f"❌ File '{input_file}' tidak ditemukan di direktori ini.")

print(f"📂 Membaca dataset: {input_file}")

# Baca dengan mode toleran agar tidak error tokenizing
df = pd.read_csv(input_file, encoding="utf-8", on_bad_lines="skip", engine="python")


#  Normalisasi nama kolom

df.columns = [c.strip().lower() for c in df.columns]

expected_cols = ["unnamed: 0", "title", "text", "label"]
available_cols = [c for c in expected_cols if c in df.columns]

# Hanya ambil kolom yang sesuai
df = df[available_cols]

# Pastikan semua kolom ada, kalau belum, tambahkan kolom kosong
for col in expected_cols:
    if col not in df.columns:
        df[col] = "" if col != "label" else "unknown"

#  Bersihkan teks di kolom 'title' dan 'text'

def clean_text(text):
    text = str(text)
    text = re.sub(r"\s+", " ", text)  # Hapus spasi berlebih
    text = re.sub(r"[\"“”‘’]", "", text)  # Hapus kutip aneh
    text = text.replace("\n", " ").replace("\r", " ")
    return text.strip()

print("🧹 Membersihkan teks...")
df["title"] = df["title"].apply(clean_text)
df["text"] = df["text"].apply(clean_text)


#  Hapus duplikat dan baris kosong

before = len(df)
df.dropna(subset=["title", "text", "label"], inplace=True)
df.drop_duplicates(subset=["title", "text"], inplace=True)
after = len(df)
print(f"📉 Menghapus {before - after} baris kosong/duplikat.")

if 'text' in df.columns:
    df = df.drop(columns=['text'])
    print("✅ Kolom 'text' berhasil dihapus.")

print("📊 Kolom setelah dihapus:", df.columns.tolist())

if 'Unnamed' in df.columns:
    df = df.drop(columns=['Unnamed'])
    print("✅ Kolom 'Unnamed' berhasil dihapus.")

print("📊 Kolom setelah dihapus:", df.columns.tolist())


#  Batasi hanya 500 baris pertama

df_500 = df.head(500)

# Simpan hasil bersih

df_500.to_csv(output_file, index=False, encoding="utf-8")

print("\n✅ File sudah bersih dan disimpan sebagai:", output_file)
print("📊 Jumlah baris akhir:", len(df_500))
print("🧱 Kolom:", list(df_500.columns))
print("\nContoh hasil:")
print(df_500.head(5))
