from flask import Flask, render_template, request, jsonify
from scoring import calculate_credit_score
from utils import fetch_user_data

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    score = None
    user_data = None
    error = None
    if request.method == 'POST':
        wallet = request.form.get('wallet','').strip()
        if not wallet:
            wallet = '0x1234567890abcdef'
        try:
            user_data = fetch_user_data(wallet)
            score = calculate_credit_score(user_data)
        except Exception as e:
            error = str(e)
    return render_template('index.html', score=score, user_data=user_data, error=error)

@app.route('/api/score')
def api_score():
    wallet = request.args.get('address','').strip()
    if not wallet:
        return jsonify({'error':'address query param required'}), 400
    try:
        user_data = fetch_user_data(wallet)
        score = calculate_credit_score(user_data)
        return jsonify({'address': wallet, 'signals': user_data, 'score': score})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
