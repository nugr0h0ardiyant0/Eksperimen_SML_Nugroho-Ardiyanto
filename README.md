# Klasifikasi kualitas anggur merah

P. Cortez, A. Cerdeira, F. Almeida, T. Matos, J. Reis (2009). [Wine Quality](https://doi.org/10.24432/C56S3T), UCI Machine Learning Repository. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Subset merah, dengan duplikat dihapus, skor diubah menjadi label biner dan data dibagi secara terstratifikasi.

Buka notebook di folder preprocessing untuk melihat lima tahap [template MSML](https://colab.research.google.com/drive/1vSTQWWgGqPGBGHvv8lbeGdoa5N92D_UC). Target 1 berarti skor minimal 6. Skor asal dikeluarkan dari fitur. Pembagian 80/20 memakai stratifikasi dan seed 42.

Dengan Python 3.12.7, jalankan dari akar repositori.

    python -m pip install -r requirements.txt
    python preprocessing/automate_Nugroho-Ardiyanto.py

Setiap push ke main atau Run workflow di tab Actions menjalankan ulang pengolahan. Unduh artefak wine-preprocessing untuk memperoleh train.csv dan test.csv terbaru. Salin keduanya ke MLProject/wine_preprocessing pada repositori Workflow-CI sebelum melatih versi data baru.
