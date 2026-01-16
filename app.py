from flask import Flask, render_template, request, redirect
import sqlite3
import mimetypes

mimetypes.add_type('text/css', '.css')

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    return redirect("/produk")

@app.route("/produk")
def produk():
    db = get_db()
    products = db.execute("SELECT * FROM products").fetchall()
    return render_template("contents/products.html", products=products)

@app.route("/produk/add", methods=["POST"])
def add_produk():
    name = request.form["name"]
    price = int(request.form["price"])
    stock = int(request.form["stock"])

    db = get_db()
    db.execute(
        "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
        (name, price, stock)
    )
    db.commit()

    return redirect("/produk")

@app.route("/produk/edit/<int:id>", methods=["GET", "POST"])
def edit_produk(id):
    db = get_db()
    
    if request.method == "POST":
        name = request.form["name"]
        price = int(request.form["price"])
        stock = int(request.form["stock"])

        db.execute(
            "UPDATE products SET name=?, price=?, stock=? WHERE id=?",
            (name, price, stock, id)
        )
        db.commit()
        return redirect("/produk")

    produk = db.execute(
        "SELECT * FROM products WHERE id=?",
        (id,)
    ).fetchone()

    return render_template("contents/edit_produk.html", produk=produk)

@app.route("/produk/delete/<int:id>")
def delete_produk(id):
    db = get_db()
    db.execute("DELETE FROM products WHERE id=?", (id,))
    db.commit()
    return redirect("/produk")


if __name__ == "__main__":
    app.run(debug=True)