#write by pnni
import requests as r
from bs4 import BeautifulSoup
import time

headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) ''AppleWebKit/537.36 (KHTML, like Gecko) ''Chrome/115.0.0.0 Safari/537.36'
 }
url = "https://byu.id/v2/home"

#respon web 

#isi pakai sessionya kalian
cookies = {
        'f5avraaaaaaaaaaaaaaaa_session_':'',
        'rubyToken':'',
        'TS01107b93' : '',
        'TS28929699027':''
        }
resp = r.get(url, headers=headers, cookies=cookies)

time.sleep(8)
#print(resp)

if resp.status_code == 200:
    sp = BeautifulSoup(resp.text, 'html.parser')
    label = sp.find('p', string='Pulsa Kamu')
    title = sp.find('title')
    nomor = sp.find('p', class_='a-txt styles_header__profile__phone__AGMK3 a-txt--dark')

    if title:
        print(title.get_text(strip=True))
        if label:
            pulsa = label.find_next_sibling('p')
            print("Pulsa Anda : ", pulsa.get_text(strip=True))
            print("Nomor Anda : ", nomor.get_text(strip=True))
    else:
        print("nothing!")
else:
    print("Website Err, Periksa Kembali URL!")

