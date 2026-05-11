from flask import Flask, request, jsonify, render_template_string
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pincodes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Pincode(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    pincode = db.Column(db.String(10), nullable=False)
    area = db.Column(db.String(200), nullable=False)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Bangalore Pincode Explorer</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 50px auto; padding: 20px; background: #f4f4f4; }
        h1 { color: #333; text-align: center; }
        .container { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        .search-box { display: flex; gap: 10px; margin-bottom: 30px; }
        input { flex: 1; padding: 12px; border: 1px solid #ddd; border-radius: 5px; font-size: 16px; }
        button { padding: 12px 24px; background: #667eea; color: white; border: none; border-radius: 5px; cursor: pointer; }
        button:hover { background: #5a67d8; }
        .result { margin-top: 20px; padding: 15px; background: #e8f4f8; border-radius: 5px; display: none; }
        .result.show { display: block; }
        .error { color: red; margin-top: 10px; }
        .note { margin-top: 30px; font-size: 12px; color: #888; text-align: center; }
    </style>
</head>
<body>
    <div class="container">
        <h1>📍 Bangalore Pincode Explorer</h1>
        <div class="search-box">
            <input type="text" id="pincodeInput" placeholder="Enter Pincode (e.g., 560001)">
            <button onclick="searchByPincode()">Search by Pincode</button>
        </div>
        <div class="search-box">
            <input type="text" id="areaInput" placeholder="Enter Area Name (e.g., Indiranagar)">
            <button onclick="searchByArea()">Search by Area</button>
        </div>
        <div id="result" class="result"></div>
        <div id="error" class="error"></div>
        <div class="note">📌 Supported pincodes: 560001-560026 (Bangalore areas)</div>
    </div>
    <script>
        function searchByPincode() {
            const pincode = document.getElementById('pincodeInput').value;
            if (!pincode) { showError('Please enter a pincode'); return; }
            fetch(`/api/search?pincode=${pincode}`)
                .then(res => res.json())
                .then(data => {
                    if (data.success) { showResult(`📍 Pincode ${pincode} belongs to:<br><strong>${data.area}</strong>`); }
                    else { showError(data.message); }
                });
        }
        function searchByArea() {
            const area = document.getElementById('areaInput').value;
            if (!area) { showError('Please enter an area name'); return; }
            fetch(`/api/search?area=${encodeURIComponent(area)}`)
                .then(res => res.json())
                .then(data => {
                    if (data.success) { showResult(`🔍 Areas matching "${area}":<br><strong>${data.pincodes.join(', ')}</strong>`); }
                    else { showError(data.message); }
                });
        }
        function showResult(message) {
            document.getElementById('result').innerHTML = `<strong>✅ Result:</strong><br>${message}`;
            document.getElementById('result').classList.add('show');
            document.getElementById('error').innerHTML = '';
        }
        function showError(message) {
            document.getElementById('error').innerHTML = message;
            document.getElementById('result').classList.remove('show');
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/search')
def search():
    pincode = request.args.get('pincode')
    area = request.args.get('area')
    if pincode:
        result = Pincode.query.filter_by(pincode=pincode).first()
        if result:
            return jsonify({'success': True, 'area': result.area})
        return jsonify({'success': False, 'message': 'Pincode not found'})
    if area:
        results = Pincode.query.filter(Pincode.area.contains(area)).all()
        if results:
            return jsonify({'success': True, 'pincodes': [r.pincode for r in results]})
        return jsonify({'success': False, 'message': 'Area not found'})
    return jsonify({'success': False, 'message': 'Please provide pincode or area'})

def init_db():
    with app.app_context():
        db.create_all()
        data = [('560001','Gandhi Nagar, Bengaluru'),('560002','Seshadripuram, Bengaluru'),('560003','Rajajinagar, Bengaluru'),('560004','Chamrajpet, Bengaluru'),('560009','Malleswaram, Bengaluru'),('560010','Yeshwanthpur, Bengaluru'),('560011','Jayanagar, Bengaluru'),('560012','Basavanagudi, Bengaluru'),('560017','Indiranagar, Bengaluru'),('560018','Domlur, Bengaluru'),('560019','Madiwala, Bengaluru'),('560020','BTM Layout, Bengaluru'),('560021','Banashankari, Bengaluru'),('560023','Jalahalli, Bengaluru'),('560024','Peenya, Bengaluru'),('560026','Vijayanagar, Bengaluru')]
        for pincode, area in data:
            if not Pincode.query.filter_by(pincode=pincode).first():
                db.session.add(Pincode(pincode=pincode, area=area))
        db.session.commit()

if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
