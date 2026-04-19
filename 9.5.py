import re
from datetime import datetime

def cari_tanggal(teks):
    pola = r'\d{4}-\d{2}-\d{2}'
    tanggal_list = re.findall(pola, teks)
    sekarang = datetime.now()
    for tgl in tanggal_list:
        tgl_obj = datetime.strptime(tgl, "%Y-%m-%d")
        selisih = (sekarang - tgl_obj).days
        print(f"{tgl_obj} selisih {selisih} hari")

teks = """
Pada tanggal 1945-08-17 Indonesia merdeka.
Pangeran Diponegoro (1785-11-11),
Pattimura (1783-06-08),
Ki Hajar Dewantara (1889-05-02).
"""
cari_tanggal(teks)

