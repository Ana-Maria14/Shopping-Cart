from flask import Flask, render_template, redirect, url_for, request, session, flash # type: ignore
import os
import json
from datetime import datetime
import uuid

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Necesar pentru sesiuni

# Încărcarea datelor de produse
from data.products import products

# Asigură-te că directorul pentru comenzi există
os.makedirs('data/orders', exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html', products=products)

@app.route('/cart')
def cart():
    # Inițializează coșul dacă nu există
    if 'cart' not in session:
        session['cart'] = {}
    
    # Calculează totalul
    total = 0
    cart_items = []
    
    # Debug - să vedem exact ce este în coș
    print("Conținutul coșului:", session['cart'])
    
    for cart_item_id, item_info in session['cart'].items():
        # Verifică dacă item_info are structura așteptată
        if not isinstance(item_info, dict) or 'product_id' not in item_info:
            print(f"Element corupt în coș: {cart_item_id} -> {item_info}")
            continue
        
        product_id = item_info['product_id']
        # Găsește produsul folosind product_id
        product = None
        for p in products:
            if p['id'] == product_id:
                product = p
                break
        
        if product:
            quantity = item_info.get('quantity', 1)  # Default la 1 dacă quantity lipsește
            item_total = product['price'] * quantity
            total += item_total
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'size': item_info.get('size', 'N/A'),
                'item_total': item_total,
                'cart_item_id': cart_item_id  # Adăugăm ID-ul pentru a putea șterge articolul
            })
        else:
            print(f"Produsul {product_id} nu a fost găsit pentru elementul {cart_item_id}")
    
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/cart/add-item/')
def add_to_cart():
    product_id = request.args.get('id')
    size = request.args.get('size')
    
    if not product_id:
        flash('ID produs invalid!')
        return redirect(url_for('index'))
    
    if not size:
        flash('Te rugăm să selectezi o mărime!')
        return redirect(url_for('index'))
    
    # Verifică dacă produsul există
    product = next((p for p in products if p['id'] == product_id), None)
    if not product:
        flash('Produsul nu a fost găsit!')
        return redirect(url_for('index'))
    
    # Verifică dacă mărimea este disponibilă pentru acest produs
    if size not in product['sizes']:
        flash(f'Mărimea {size} nu este disponibilă pentru acest produs!')
        return redirect(url_for('index'))
    
    # Inițializează coșul dacă nu există
    if 'cart' not in session:
        session['cart'] = {}
    
    # Creează un id unic pentru fiecare combinație produs+mărime
    cart_item_id = f"{product_id}_{size}"
    
    # Adaugă produsul în coș sau incrementează cantitatea
    if cart_item_id in session['cart']:
        session['cart'][cart_item_id]['quantity'] += 1
    else:
        session['cart'][cart_item_id] = {
            'product_id': product_id,
            'size': size,
            'quantity': 1
        }
    
    # Salvează sesiunea
    session.modified = True
    
    flash(f'Produsul "{product["name"]}" mărimea {size} a fost adăugat în coș!')
    return redirect(url_for('index'))

@app.route('/cart/remove-item')
def remove_from_cart():
    item_id = request.args.get('id')
    
    if not item_id or 'cart' not in session or item_id not in session['cart']:
        flash('Produsul nu a fost găsit în coș!')
        return redirect(url_for('cart'))
    
    # Obține informații despre produs înainte de a-l șterge
    item_info = session['cart'][item_id]
    if isinstance(item_info, dict) and 'product_id' in item_info:
        product_id = item_info['product_id']
        size = item_info.get('size', 'N/A')
        
        # Găsește produsul în lista de produse
        product = None
        for p in products:
            if p['id'] == product_id:
                product = p
                break
        
        if product:
            # Șterge produsul din coș
            del session['cart'][item_id]
            session.modified = True
            flash(f'Produsul "{product["name"]}" mărimea {size} a fost eliminat din coș!')
        else:
            # Chiar dacă produsul nu a fost găsit în lista de produse, tot îl ștergem din coș
            del session['cart'][item_id]
            session.modified = True
            flash('Produsul a fost eliminat din coș!')
    else:
        # Elementul nu are structura așteptată, îl ștergem oricum
        del session['cart'][item_id]
        session.modified = True
        flash('Produsul a fost eliminat din coș!')
    
    return redirect(url_for('cart'))

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if 'cart' not in session or not session['cart']:
        flash('Coșul este gol! Adaugă produse înainte de a finaliza comanda.')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        # Colectează datele din formular
        order_data = {
            'id': str(uuid.uuid4()),
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'customer': {
                'full_name': request.form.get('full_name'),
                'email': request.form.get('email'),
                'phone': request.form.get('phone'),
                'address': request.form.get('address'),
                'payment_method': request.form.get('payment_method')
            },
            'items': []
        }
        
        # Adaugă produsele din coș în comandă
        total = 0
        for item_id, item_info in session['cart'].items():
            product_id = item_info['product_id']
            product = next((p for p in products if p['id'] == product_id), None)
            if product:
                quantity = item_info['quantity']
                item_total = product['price'] * quantity
                total += item_total
                order_data['items'].append({
                    'id': product_id,
                    'name': product['name'],
                    'price': product['price'],
                    'size': item_info['size'],
                    'quantity': quantity,
                    'item_total': item_total
                })
        
        order_data['total'] = total
        
        # Salvează comanda în fișier
        order_file = os.path.join('data/orders', f"{order_data['id']}.json")
        with open(order_file, 'w') as f:
            json.dump(order_data, f, indent=4)
        
        # Afișează detaliile comenzii în consolă (pentru debugging)
        print("Comandă nouă:")
        print(json.dumps(order_data, indent=4))
        
        # Golește coșul
        session['cart'] = {}
        session.modified = True
        
        # Redirecționează către o pagină de confirmare (poate fi implementată opțional)
        flash('Comanda ta a fost plasată cu succes! Mulțumim pentru cumpărături.')
        return redirect(url_for('index'))
    
    # Pentru metoda GET, afișează formularul de checkout cu produsele din coș
    cart_items = []
    total = 0
    
    for item_id, item_info in session['cart'].items():
        product_id = item_info['product_id']
        product = next((p for p in products if p['id'] == product_id), None)
        if product:
            quantity = item_info['quantity']
            item_total = product['price'] * quantity
            total += item_total
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'size': item_info['size'],
                'item_total': item_total
            })
    
    return render_template('checkout.html', cart_items=cart_items, total=total)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.context_processor
def utility_processor():
    def cart_count():
        if 'cart' not in session or not session['cart']:
            return 0
        total = 0
        for item in session['cart'].values():
            if isinstance(item, dict) and 'quantity' in item:
                total += item['quantity']
        return total
    return dict(cart_count=cart_count)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)