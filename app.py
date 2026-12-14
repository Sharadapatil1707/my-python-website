from flask import Flask, render_template, request
import urllib.request
import json
import os
from datetime import date
app = Flask(__name__)

def get_live_weather():
    try:
        url = "https://api.open-meteo.com/v1/forecast?latitude=12.97&longitude=77.59&current=temperature_2m,precipitation&timezone=Asia%2FKolkata"
        with urllib.request.urlopen(url, timeout=5) as response:
            data = json.loads(response.read())
            temp = data['current']['temperature_2m']
            rain = data['current']['precipitation']
            if rain > 0:
                return f"Weather: Bengaluru me Baarish ho rahi hai! Temp {temp}C"
            else:
                return f"Weather: Bengaluru me Mausam saaf hai, Temp {temp}C, Baarish nahi hai"
    except:
        return "Weather: No rain tomorrow"

def load_extra_products():
    if os.path.exists('my_products.json'):
        with open('my_products.json') as f:
            return json.load(f)
    return []

translations = {
    "en": {"title": "Local Farmer Information System", "veg": "Vegetables", "fruit": "Fruits", "crop": "Crops & Pulses", "weather": "Weather: No rain tomorrow", "call": "Call Farmer", "scheme": "Govt Schemes: PM Kisan - Rs 6000 per year"},
    "hi": {"title": "Local Kisan Jankari System", "veg": "Sabziya", "fruit": "Fal", "crop": "Fasal aur Dal", "weather": "Mausam: Kal Baarish Nahi Hogi", "call": "Kisan Ko Call Karo", "scheme": "Sarkari Yojna: PM Kisan - Saal me Rs 6000"},
    "kn": {"title": "Sthaniya Raita Mahiti Vyavasthe", "veg": "Tarakari", "fruit": "Hannu", "crop": "Bele Mattu Danya", "weather": "Havaman: Naale Male Illa", "call": "Raitarige Call Madi", "scheme": "Sarkari Yojne: PM Kisan - Varshakke Rs 6000"}
}

vegetables = [
    {"name": "Tamatar / Tomato", "price": "Rs 25 / Kg", "farmer": "Ramesh - Bengaluru", "phone": "+91 98XXX 00001", "emoji": "🍅"},
    {"name": "Pyaaz / Onion", "price": "Rs 30 / Kg", "farmer": "Suresh - Mysuru", "phone": "+91 98XXX 00002", "emoji": "🧅"},
    {"name": "Aloo / Potato", "price": "Rs 28 / Kg", "farmer": "Mahesh - Mandya", "phone": "+91 98XXX 00003", "emoji": "🥔"},
    {"name": "Gajar / Carrot", "price": "Rs 35 / Kg", "farmer": "Geeta - Kolar", "phone": "+91 98XXX 00004", "emoji": "🥕"},
    {"name": "Gobhi / Cauliflower", "price": "Rs 30 / Kg", "farmer": "Manjunath - Hassan", "phone": "+91 98XXX 00005", "emoji": "🥦"},
    {"name": "Baingan / Brinjal", "price": "Rs 22 / Kg", "farmer": "Lakshmi - Tumakuru", "phone": "+91 98XXX 00006", "emoji": "🍆"},
]
fruits = [
    {"name": "Kela / Banana", "price": "Rs 20 / Dozen", "farmer": "Priya - Ramanagara", "phone": "+91 98XXX 00007", "emoji": "🍌"},
    {"name": "Seb / Apple", "price": "Rs 120 / Kg", "farmer": "Anil - Belagavi", "phone": "+91 98XXX 00008", "emoji": "🍎"},
    {"name": "Santra / Orange", "price": "Rs 60 / Kg", "farmer": "Sunita - Chikkaballapur", "phone": "+91 98XXX 00009", "emoji": "🍊"},
    {"name": "Aam / Mango", "price": "Rs 80 / Kg", "farmer": "Venkatesh - Kolar", "phone": "+91 98XXX 00010", "emoji": "🥭"},
    {"name": "Angoor / Grapes", "price": "Rs 90 / Kg", "farmer": "Kavita - Vijayapura", "phone": "+91 98XXX 00011", "emoji": "🍇"},
    {"name": "Papita / Papaya", "price": "Rs 30 / Kg", "farmer": "Raju - Mysuru", "phone": "+91 98XXX 00012", "emoji": "🥝"},
]
crops = [
    {"name": "Gehun / Wheat", "price": "Rs 2400 / Quintal", "farmer": "Basavaraj - Dharwad", "phone": "+91 98XXX 00013", "emoji": "🌾"},
    {"name": "Chawal / Rice", "price": "Rs 3200 / Quintal", "farmer": "Shankar - Mandya", "phone": "+91 98XXX 00014", "emoji": "🍚"},
    {"name": "Soya / Soybean", "price": "Rs 4800 / Quintal", "farmer": "Kumar - Kalaburagi", "phone": "+91 98XXX 00015", "emoji": "🫘"},
    {"name": "Toor Dal / Toor", "price": "Rs 7500 / Quintal", "farmer": "Mallesh - Bidar", "phone": "+91 98XXX 00016", "emoji": "🥣"},
    {"name": "Chana / Chickpea", "price": "Rs 5400 / Quintal", "farmer": "Deepa - Gadag", "phone": "+91 98XXX 00017", "emoji": "🫐"},
    {"name": "Moong Dal / Moong", "price": "Rs 8600 / Quintal", "farmer": "Prakash - Raichur", "phone": "+91 98XXX 00018", "emoji": "🟢"},
    {"name": "Makka / Maize", "price": "Rs 2200 / Quintal", "farmer": "Nagesh - Davangere", "phone": "+91 98XXX 00019", "emoji": "🌽"},
    {"name": "Kapass / Cotton", "price": "Rs 7100 / Quintal", "farmer": "Savita - Haveri", "phone": "+91 98XXX 00020", "emoji": "☁️"},
]

@app.route('/')
def home():
    lang = request.args.get('lang', 'en')
    text = translations.get(lang, translations['en']).copy()
    text['weather'] = get_live_weather()
    text['today'] = f"Rate Date: {date.today()} - Mandi Rate"
    extra = load_extra_products()
    all_veg = vegetables.copy()
    all_fruits = fruits.copy()
    all_crops = crops.copy()
    for item in extra:
        if 'emoji' not in item:
            item['emoji'] = "🌱"
        if item['category'] == 'Vegetable':
            all_veg.append(item)
        elif item['category'] == 'Fruit':
            all_fruits.append(item)
        else:
            all_crops.append(item)
    return render_template('index.html', t=text, veg=all_veg, fruits=all_fruits, crops=all_crops)

@app.route('/add', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        new_item = {"name": request.form['name'], "price": request.form['price'], "farmer": request.form['farmer'], "phone": request.form['phone'], "category": request.form['category'], "emoji": request.form['emoji']}
        data = load_extra_products()
        data.append(new_item)
        with open('my_products.json', 'w') as f:
            json.dump(data, f)
        return "<h2>Product Add Ho Gaya!</h2><a href='/'>Home Pe Jao</a>"
    return render_template('add.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)