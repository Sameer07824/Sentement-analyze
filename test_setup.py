import sys

print("Testing Python setup...")
print(f"Python version: {sys.version}")

try:
    import flask
    print("✓ Flask installed")
except ImportError:
    print("✗ Flask NOT installed - Run: pip install Flask")

try:
    import flask_cors
    print("✓ flask-cors installed")
except ImportError:
    print("✗ flask-cors NOT installed - Run: pip install flask-cors")

try:
    import textblob
    print("✓ textblob installed")
except ImportError:
    print("✗ textblob NOT installed - Run: pip install textblob")

print("\nIf all packages are installed, run:")
print("python app.py")
