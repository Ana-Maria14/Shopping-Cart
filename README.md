*** SoftStyle - Magazin de haine online ***
Un magazin web simplu de haine dezvoltat cu Flask, Bootstrap și Jinja2. Aplicația implementează funcționalități de bază de e-commerce, inclusiv vizualizarea produselor, adăugarea în coș și procesarea comenzilor.

*** Funcționalități ***
-> Pagină principală cu afișarea produselor disponibile
-> Coș de cumpărături persistent între sesiuni cu posibilitatea de adăugare/eliminare produse
-> Pagină de finalizare a comenzii cu formular complet pentru datele clientului
-> Pagină de contact cu informații complete despre magazin
-> Stocare comenzi în fișiere JSON cu detalii complete

*** Structura proiectului ***
SoftStyle/
├── server.py               # Aplicația principală Flask cu toate rutele
├── requirements.txt        # Dependențe Python necesare
├── Dockerfile              # Configurare pentru containerizare Docker
├── README.md              # Documentația proiectului
├── static/                 # Resurse statice (CSS, JS, imagini)
│   ├── css/
│   │   └── style.css       # Stiluri personalizate pentru tema soft
│   ├── js/                 # Fișiere JavaScript (opțional)
│   └── img/                # Imagini pentru produse (placeholder-uri)
├── templates/              # Șabloane Jinja2
│   ├── base.html           # Șablon de bază cu header, footer, navigare
│   ├── index.html          # Pagina principală cu lista de produse
│   ├── cart.html           # Pagina coșului de cumpărături
│   ├── checkout.html       # Formularul de finalizare comandă
│   └── contact.html        # Pagina de contact cu informații magazin
└── data/                   # Date pentru aplicație
    ├── products.py         # Lista produselor hardcodate (8 produse haine)
    └── orders/             # Directorul unde sunt salvate comenzile în JSON

*** Accesare aplicatie ***

Metoda 1: Folosind Python direct

Creează și activează un mediu virtual Python:
bashpython -m venv venv

# Pe Linux/Mac:
source venv/bin/activate

# Pe Windows:
venv\Scripts\activate

Instalează dependențele:
bashpip install -r requirements.txt

Creează directorul pentru imagini (opțional):
bashmkdir -p static/img

Rulează aplicația:
bashpython server.py

Deschide browserul la: http://localhost:5000

Metoda 2: Folosind Docker (Recomandat)

Construiește imaginea Docker:
bashdocker build -t iap1-tema ./

Rulează containerul:
bashdocker run -p 5000:5000 -it iap1-tema

Accesează aplicația la: http://localhost:5000

*** Functionalitati implementate: ***

Templating cu Jinja2: Toate paginile folosesc un șablon de bază comun
Rutele Flask necesare:

/ - Pagina principală cu produse
/cart - Coșul de cumpărături
/cart/add-item/?id=X - Adăugare produs în coș
/cart/remove-item?id=X - Eliminare produs din coș
/checkout (GET/POST) - Formularul de finalizare
/contact - Pagina de contact

Coș persistent: Folosește sesiuni Flask pentru persistență
Formular checkout: Cu toate câmpurile necesare (full_name, email, phone, address, payment_method)
Stocare comenzi: În fișiere JSON
Design Bootstrap: Layout responsive cu componente moderne
Containerizare Docker: Dockerfile funcțional cu Alpine Linux

Design personalizat: Temă cu culori pastelate și font-uri elegante
Imagini produse: Placeholder-uri pentru toate produsele
Calculare taxe: Taxa de livrare (19.99 lei) inclusă în total
Validare formular: Câmpuri obligatorii marcate și validare HTML5
Mesaje flash: Notificări pentru acțiuni utilizator (adăugare/eliminare din coș)
Sumar comandă: Afișare detaliată în checkout cu prețuri individuale
Design cards: Layout modern cu hover effects și animații CSS
Footer informativ: Cu linkuri sociale și informații contact