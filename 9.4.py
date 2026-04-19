import re
def panjang_kata(teks):
    kata = re.findall(r'\b\w+\b', teks)
    terpendek = min(kata, key=len)
    terpanjang = max(kata, key=len)
    print(f"terpendek: {terpendek}")
    print(f"terpanjang: {terpanjang}")

kalimat = "red snakes and a black frog in the pool"
panjang_kata(kalimat)