import re
def hapus_spasi(teks):
    hasil = re.sub(r'\s+', ' ', teks).strip()
    return hasil

teks = "saya   tidak   suka memancing ikan   "
print(hapus_spasi(teks))