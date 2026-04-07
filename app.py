from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    # Renders the main page
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    user_input = data.get('number')

    try:
        # Convert input to float to handle decimals, or int for whole numbers
        number = float(user_input)
        result = number + 1
        return jsonify({'success': True, 'result': result})
    except (ValueError, TypeError):
        # Throw error if input is non-numeric
        return jsonify({'success': False, 'error': 'Invalid input! Please enter a number.'}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)