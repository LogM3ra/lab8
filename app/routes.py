from flask import request, render_template, render_template_string
from .database import get_connection
def register_routes(app):
    @app.route("/")
    def index():
        return render_template("index.html")
    @app.route("/products")
    def products():
        with get_connection() as conn: rows=conn.execute("SELECT id,name,price FROM products").fetchall()
        return render_template("products.html", products=rows)
    @app.route("/search")
    def search():
        term=request.args.get("q", "")
        # INTENTIONALLY VULNERABLE: unsafe query construction for the classroom exercise.
        query = "SELECT id,name,price FROM products WHERE name LIKE ?"
        with get_connection() as conn: rows=conn.execute(query, (f"%{term}%",)).fetchall()
        # INTENTIONALLY VULNERABLE: unsafe user-controlled HTML rendering.
        return render_template_string("<h1>Search</h1><p>Search term: "+term+"</p><ul>"+"".join(f"<li>{r[1]} — {r[2]}</li>" for r in rows)+"</ul><a href='/'>Home</a>")
    @app.route("/health")
    def health(): return {"status":"ok"}
