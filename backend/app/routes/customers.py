
from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.customer import Customer

customer_bp = Blueprint("customers", __name__)


# GET: Retrieve all customers
@customer_bp.route("/", methods=["GET"])
def get_customers():
    customers = Customer.query.all()

    return jsonify([
        {
            "id": customer.id,
            "name": customer.name,
            "email": customer.email,
            "phone": customer.phone,
            "address": customer.address
        }
        for customer in customers
    ]), 200


# POST: Create a new customer
@customer_bp.route("/", methods=["POST"])
def create_customer():
    data = request.get_json()

    if not data or not data.get("name"):
        return jsonify({
            "error": "Customer name is required"
        }), 400

    customer = Customer(
        name=data["name"],
        email=data.get("email"),
        phone=data.get("phone"),
        address=data.get("address")
    )

    db.session.add(customer)
    db.session.commit()

    return jsonify({
        "message": "Customer created successfully",
        "customer_id": customer.id
    }), 201
