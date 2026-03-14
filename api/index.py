import os
from flask import Flask, render_template, request, redirect
import psycopg2
import psycopg2.extras

app = Flask(__name__, template_folder="../templates", static_folder="../static")

def get_db():
    DATABASE_URL = os.environ.get('DATABASE_URL')
    conn = psycopg2.connect(DATABASE_URL)
    return conn


@app.route("/")
def login():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login_check():
    user = request.form["username"]
    password = request.form["password"]

    if user == "admin" and password == "admin123":
        return redirect("/admin")

    return redirect("/customer")


@app.route('/customer')
def customer():
    return render_template('customer.html')


@app.route("/product/<product>")
def product(product):

    products = {
        "classic_suit": "/static/images/dress1.jpg",
        "blazer": "/static/images/dress2.jpg",
        "sherwani": "/static/images/dress3.jpg",
        "tuxedo": "/static/images/dress4.jpg",
        "indo_western": "/static/images/dress5.jpg",
        "waistcoat": "/static/images/dress6.jpg",
        "bandhgala": "/static/images/dress7.jpg",
        "kurta_set": "/static/images/dress8.jpg",
        "party_blazer": "/static/images/dress9.jpg"
    }

    image = products.get(product, "/static/images/dress1.jpg")

    return render_template("product.html", product=product, image=image)
import random
import os

@app.route('/submit_design', methods=['POST'])
def submit_design():

    name = request.form['name']
    phone = request.form['phone']
    address = request.form['address']
    description = request.form['description']

    file = request.files['design']
    filename = file.filename

    # Save to /tmp/images for Vercel
    os.makedirs('/tmp/images', exist_ok=True)
    file.save(os.path.join('/tmp/images', filename))

    # generate order id
    orderid = random.randint(1000,9999)

    payment = "Pending"

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
"INSERT INTO orders (name, phone, address, description, design, orderid, payment) VALUES (%s, %s, %s, %s, %s, %s, %s)",
(name, phone, address, description, filename, orderid, payment)
)
    conn.commit()
    conn.close()

    return redirect(f"/payment/{orderid}")

@app.route("/payment/<orderid>")
def payment(orderid):
    return render_template("payment.html", orderid=orderid)


@app.route("/confirm_payment", methods=["POST"])
def confirm_payment():
    orderid = request.form["orderid"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE orders SET payment='Confirmed' WHERE orderid=%s", (orderid,)
    )
    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/admin")
def admin():
    conn = get_db()
    cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute("SELECT * FROM orders")
    orders = cursor.fetchall()
    conn.close()

    return render_template("admin.html", orders=orders)
@app.route("/track", methods=["GET","POST"])
def track():

    orders = None

    if request.method == "POST":

        phone = request.form["phone"]

        conn = get_db()
        cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

        cursor.execute("SELECT * FROM orders WHERE phone=%s", (phone,))
        orders = cursor.fetchall()

        conn.close()

    return render_template("track.html", orders=orders)
@app.route("/upload_final", methods=["POST"])
def upload_final():

    import os

    order_id = request.form["order_id"]
    file = request.files["final_design"]

    filename = file.filename

    # Save to /tmp/images for Vercel
    os.makedirs('/tmp/images', exist_ok=True)
    file.save(os.path.join('/tmp/images', filename))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE orders SET final_design=%s WHERE orderid=%s",
        (filename, order_id)
    )

    conn.commit()
    conn.close()

    return redirect("/admin")


@app.route('/uploaded/<filename>')
def uploaded_file(filename):
    return send_from_directory('/tmp/images', filename)


if __name__ == "__main__":
    app.run(debug=True)

# For Vercel deployment
app = app