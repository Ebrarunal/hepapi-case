#import json
#config = json.load(open('db_config.json'))  #load db in json format
# bunu yorum satırına aldım çünkü;
# Veritabanı bilgileri artık db_config.json dosyasından okunmuyor.
# Kubernetes ConfigMap (ve gerekirse Secret) üzerinden gelen
# environment variable'lar kullanılıyor.
import os

config = {
    "db": {
        "url": os.getenv("MONGO_URL"),
        "name": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER", ""),
        "password": os.getenv("DB_PASSWORD", "")
    }
}

#DB_USER ve DB_PASSWORD şu an kullanılmasa da ileride Secret'a geçersen kodu tekrar değiştirmek zorunda kalmazsın.