from flask import Flask,render_template,request,redirect
from config import Config
from models import db,User,Product,Order
from flask_login import LoginManager,login_user,logout_user,login_required,current_user
from werkzeug.security import generate_password_hash,check_password_hash
app=Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
login_manager=LoginManager(app)
@login_manager.user_loader
def load_user(uid): return User.query.get(int(uid))
cart=[]
@app.route("/")
def home():
    return render_template("index.html",products=Product.query.all())
@app.route("/register",methods=["GET","POST"])
def register():
    if request.method=="POST":
        db.session.add(User(username=request.form["username"],password=generate_password_hash(request.form["password"])))
        db.session.commit()
        return redirect("/login")
    return render_template("register.html")
@app.route("/login",methods=["GET","POST"])
def login():
    if request.method=="POST":
        u=User.query.filter_by(username=request.form["username"]).first()
        if u and check_password_hash(u.password,request.form["password"]):
            login_user(u); return redirect("/")
    return render_template("login.html")
@app.route("/logout")
@login_required
def logout(): logout_user(); return redirect("/")
@app.route("/addcart/<int:id>")
@login_required
def addcart(id):
    cart.append(Product.query.get(id)); return redirect("/cart")
@app.route("/cart")
@login_required
def showcart():
    total=sum(i.price for i in cart)
    return render_template("cart.html",cart=cart,total=total)
@app.route("/checkout")
@login_required
def checkout():
    total=sum(i.price for i in cart)
    for i in cart:
        db.session.add(Order(user_id=current_user.id,product_name=i.name,quantity=1,total=i.price))
    db.session.commit(); cart.clear()
    return render_template("checkout.html",total=total)
@app.route("/orders")
@login_required
def orders():
    return render_template("orders.html",orders=Order.query.filter_by(user_id=current_user.id))
@app.route("/admin")
@login_required
def admin():
    if current_user.role!="admin": return "Access Denied"
    return render_template("admin.html",products=Product.query.all())
@app.route("/addproduct",methods=["GET","POST"])
@login_required
def addproduct():
    if current_user.role!="admin": return "Access Denied"
    if request.method=="POST":
        db.session.add(Product(name=request.form["name"],price=request.form["price"],description=request.form["description"],image=request.form["image"]))
        db.session.commit(); return redirect("/admin")
    return render_template("add_product.html")
def seed_data():
    if not User.query.first():
        admin = User(username="admin", password=generate_password_hash("admin123"), role="admin")
        customer = User(username="customer", password=generate_password_hash("customer123"), role="user")
        db.session.add_all([admin, customer])
        db.session.commit()
        print("Seeded users: admin/admin123 (admin), customer/customer123 (user)")

    if not Product.query.first():
        products = [
            Product(name="Smartphone", price=29999.0, description="A premium high-performance smartphone.", image="smartphone.jpg"),
            Product(name="Laptop", price=65000.0, description="Powerful business and gaming laptop.", image="laptop.jpg"),
            Product(name="Wireless Headphones", price=4500.0, description="Noise-cancelling over-ear headphones.", image="headphones.jpg"),
            Product(name="Smartwatch", price=8999.0, description="Water-resistant fitness smartwatch.", image="smartwatch.jpg"),
        ]
        db.session.add_all(products)
        db.session.commit()
        print("Seeded 4 mock products.")

if __name__=="__main__":
    with app.app_context():
        db.create_all()
        seed_data()
    app.run(debug=True)
