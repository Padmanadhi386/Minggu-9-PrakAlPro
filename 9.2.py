import re
def hitung_kata(teks, kata):
    pola = r'\b' + re.escape(kata) + r'\b'
    hasil = re.findall(pola, teks, re.IGNORECASE)
    print(f"{kata} ada {len(hasil)} buah")

kalimat = "Saya mau makan. Makan itu wajib. Mau siang atau malam saya wajib makan"
hitung_kata(kalimat, "makan")