# Folosim imaginea de bază Python Alpine pentru o imagine mai mică
FROM python:3.9-alpine

# Setăm directorul de lucru în container
WORKDIR /app

# Copiem fișierele de dependințe
COPY requirements.txt .

# Instalăm dependențele
RUN pip install --no-cache-dir -r requirements.txt

# Copiem restul codului sursă
COPY . .

# Creăm directorul pentru comenzi dacă nu există
RUN mkdir -p data/orders

# Expunem portul 5000
EXPOSE 5000

# Comandă pentru rularea aplicației
CMD ["python", "server.py"]