import pandas as pd
import pandas as pd
import numpy as np
# 1. Load Data
df = pd.read_csv(r'D:\Tugas Dibimbing\transaksi_kotor.csv', sep=';', encoding='utf-8-sig')

# 2. Cek Kondisi Awal (Untuk memastikan masalahnya)
print("Data awal (5 baris pertama):")
print(df.head())
print("\nMissing values per kolom:")
print(df.isnull().sum())
print(f"\nJumlah duplikat: {df.duplicated().sum()}")

# 3. Proses Pembersihan
# A. Hapus duplikat
df = df.drop_duplicates()

# B. Isi missing value email dengan teks default
df['email'] = df['email'].fillna('tidak_diketahui@email.com')

df['kategori_transaksi'] = np.where(
    df['total'] < 100000, 'kecil', 
    np.where(df['total'] <= 500000, 'sedang', 'besar')
)
# C. Isi missing value total dengan nilai median
median_total = df['total'].median()
df['total'] = df['total'].fillna(median_total)

# 4. Verifikasi Akhir
print("\n--- Setelah Cleaning ---")
print(f"Missing values total: {df.isnull().sum().sum()}")
print(f"Duplikasi tersisa: {df.duplicated().sum()}")

# 5. Simpan ke file baru
df.to_csv('transaksi_bersih.csv', index=False)
print("\nFile 'transaksi_bersih.csv' berhasil dibuat!")