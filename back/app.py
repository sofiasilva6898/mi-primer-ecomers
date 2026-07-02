from flask import Flask, jsonify , request
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Product(db.Model):
    __tablename__ = "products"
    id = db.Column(db.Integer, primary_key=True)
    img = db.Column(db.String(255), nullable=False)
    nombre = db.Column(db.String(255), nullable=False)
    descripcion = db.Column(db.Text)
    precio = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False)
    def to_dict(self):
        return{
            "id": self.id,
            "img": self.img,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "precio": self.precio,
            "stock": self.stock,
        }
with app.app_context():
    db.create_all()
@app.route("/products")
def get_products():
    products = Product.query.all()
    return jsonify([product.to_dict()for product in products])

@app.route("/products", methods=["POST"])
def create_products():
    data = request.json
    product = Product (
        img=data["img"],
        nombre=data["nombre"],
        descripcion=data["descripcion"],
        precio=data["precio"],
        stock=data["stock"]
    )
    
    db.session.add(product)
    db.session.commit()
    return jsonify(product.to_dict()), 201

if __name__ == "__main__" :   
    app.run(debug=True) 

