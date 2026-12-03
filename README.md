
# HYDROWALLAI
### AI-Based Atmospheric Water Harvesting System

## 1. Deskripsi
HydrowallAI merupakan rancangan sistem pemanenan air atmosfer berbasis adsorpsi silica gel yang dilengkapi model Machine Learning XGBoost untuk memprediksi kelembapan relatif udara keluar.

## 2. Teknologi
- Adsorben: Silica gel
- Algoritma: XGBoost Regressor
- Bahasa pemrograman: Python
- Framework website: Flask
- Pengolahan data: Pandas dan NumPy
- Visualisasi: Matplotlib

## 3. Dataset
Dataset eksperimen adsorpsi uap air pada silica gel dari Yeboah dan Darkwa (2021).

DOI: https://doi.org/10.17632/xzss43z4fw.3

## 4. Model
- Data latih: 7.560
- Data uji: 7.174
- Target prediksi: Outlet Relative Humidity

## 5. Hasil Evaluasi
- MAE: 6,66
- RMSE: 9,26
- R²: 0,3352
- Baseline MAE: 12,82

## 6. Cara Menjalankan
1. Instal dependensi:
   pip install flask pandas numpy xgboost joblib matplotlib
2. Jalankan aplikasi:
   py app.py
3. Buka browser:
   http://127.0.0.1:5000

## 7. Batasan
Model memprediksi kelembapan relatif udara keluar dan belum memprediksi volume air yang dihasilkan. Sistem masih berupa rancangan konseptual dan simulasi berbasis data, bukan prototipe fisik yang telah diuji.
