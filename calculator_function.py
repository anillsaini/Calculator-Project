#!/usr/bin/env python3
"""Calculator Function Flask app.

This module runs a simple calculator backend with a web front end.
The HTML template should live in the templates/ folder.
"""

from pathlib import Path
from flask import Flask, render_template, request, jsonify

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_DIR = BASE_DIR / "templates"

app = Flask(__name__, template_folder=str(TEMPLATE_DIR))


def add_numbers(a: float, b: float) -> float:
    return a + b


def add_with_input(num1: float, num2: float) -> str:
    result = add_numbers(num1, num2)
    return f"The sum of {num1} and {num2} is {result}"


def get_and_print(user_input: str) -> str:
    return f"You entered: {user_input}"


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/add', methods=['POST'])
def handle_add():
    try:
        data = request.json or {}
        num1 = float(data.get('num1', 0))
        num2 = float(data.get('num2', 0))
        result = add_with_input(num1, num2)
        return jsonify({'success': True, 'result': result})
    except ValueError:
        return jsonify({'success': False, 'error': 'Please enter valid decimal numbers'})


@app.route('/process', methods=['POST'])
def handle_process():
    try:
        data = request.json or {}
        user_input = data.get('text', '')
        result = get_and_print(user_input)
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


def main() -> None:
    app.run(debug=True, port=5000)


if __name__ == '__main__':
    main()
