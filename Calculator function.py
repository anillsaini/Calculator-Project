from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Python logic from Firstcode.py
def add_numbers(a, b):
    return a + b

#def get_and_print(user_input):
    #return f"You entered: {user_input}"

def add_with_input(num1, num2):
    result = add_numbers(num1, num2)
    return f"The sum of {num1} and {num2} is {result}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['POST'])
def handle_add():
    try:
        data = request.json
        num1 = float(data.get('num1', 0))
        num2 = float(data.get('num2', 0))
        result = add_with_input(num1, num2)
        return jsonify({'success': True, 'result': result})
    except ValueError:
        return jsonify({'success': False, 'error': 'Please enter valid decimal numbers'})

@app.route('/process', methods=['POST'])
def handle_process():
    try:
        data = request.json
        user_input = data.get('text', '')
        result = get_and_print(user_input)
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    #print('Thanks Karthi')
    app.run(debug=True, port=5000)
