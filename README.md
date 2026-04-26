# Calculator Function

A simple Flask-based calculator app that runs locally and is ready for GitHub deployment.

## Project structure

- `calculator_function.py` — executable Flask app entrypoint
- `requirements.txt` — Python dependencies
- `templates/index.html` — HTML frontend template

## Setup

1. Create and activate a Python virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python calculator_function.py
```

4. Open the browser at:

```
http://localhost:5000
```

## Notes

- The HTML page should remain in the `templates/` directory.
- The app accepts decimal values for calculation.
- This repository layout is suitable for GitHub and can be extended for deployment.
