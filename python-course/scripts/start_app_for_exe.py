import os
from webapp.app import app

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '127.0.0.1')
    print(f"Starting app from exe on {host}:{port}")
    app.run(debug=True, host=host, port=port)
