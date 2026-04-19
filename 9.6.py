import re
import random
import string

def generate_password():
    karakter = string.ascii_letters + string.digits
    return ''.join(random.choice(karakter) for _ in range(8))

def proses_email(teks):
    pola = r'[\w\.-]+@[\w\.-]+'
    emails = re.findall(pola, teks)
    for email in emails:
        username = email.split('@')[0]
        password = generate_password()
        
        print(f"{email} username: {username} , password: {password}")

teks = """
anton@mail.com dimiliki oleh antonius
budi@gmail.co.id dimiliki oleh budi anwari
slamet@getnada.com dimiliki oleh slamet slumut
matahari@tokopedia.com dimiliki oleh toko matahari
"""
proses_email(teks)