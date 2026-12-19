import os
from app import create_app
from app.database import init_db
app=create_app()
init_db()
if __name__ == "__main__":
    # INTENTIONALLY INSECURE lab configuration: debug enabled.
    host = "0.0.0.0" if os.environ.get("IN_DOCKER") == "1" else "127.0.0.1"
    app.run(host=host, port=5000, debug=True)
