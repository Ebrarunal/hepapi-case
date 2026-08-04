FROM python:3.12

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt 
#pip install->Paketi indirip sisteme kurar.

#klasörde bulunan tüm dosyaları al ve container içindeki /app klasörüne kopyala
COPY . .

#uygulama 5000 portunda dinliyor.
EXPOSE 5000

CMD ["python", "src/app.py"]