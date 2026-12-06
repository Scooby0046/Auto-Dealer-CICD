
import os
from datetime import date

from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://autodealer:autodealer_dev@localhost:5432/autodealer"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Vehicle(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    registration_number = db.Column(db.String(20), unique=True, nullable=False)
    make = db.Column(db.String(50), nullable=False)
    model = db.Column(db.String(50), nullable=False)
    customer_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)


class ServiceBooking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    vehicle_id = db.Column(
        db.Integer, db.ForeignKey("vehicle.id"), nullable=False
    )
    service_type = db.Column(db.String(100), nullable=False)
    scheduled_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(30), default="Booked", nullable=False)

    vehicle = db.relationship("Vehicle", backref="bookings")


@app.route("/")
def home():
    return jsonify({
        "project": "Auto Dealer CI/CD & Cloud Deployment",
        "message": "Vehicle Service Management API",
        "status": "running"
    })


@app.route("/health")
def health():
    try:
        db.session.execute(text("SELECT 1"))
        return jsonify({"status": "healthy", "database": "connected"}), 200
    except Exception:
        db.session.rollback()
        return jsonify({"status": "unhealthy", "database": "disconnected"}), 503


@app.route("/api/vehicles", methods=["GET"])
def get_vehicles():
    vehicles = Vehicle.query.order_by(Vehicle.id).all()
    return jsonify([
        {
            "id": v.id,
            "registration_number": v.registration_number,
            "make": v.make,
            "model": v.model,
            "customer_name": v.customer_name,
            "phone": v.phone
        }
        for v in vehicles
    ])


@app.route("/api/vehicles", methods=["POST"])
def add_vehicle():
    data = request.get_json(silent=True) or {}

    required = [
        "registration_number", "make", "model",
        "customer_name", "phone"
    ]

    if any(not isinstance(data.get(field), str) or not data[field].strip()
           for field in required):
        return jsonify({"error": "All vehicle fields are required"}), 400

    vehicle = Vehicle(
        registration_number=data["registration_number"].strip().upper(),
        make=data["make"].strip(),
        model=data["model"].strip(),
        customer_name=data["customer_name"].strip(),
        phone=data["phone"].strip()
    )

    db.session.add(vehicle)

    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({"error": "Vehicle registration number may already exist"}), 409

    return jsonify({
        "message": "Vehicle registered successfully",
        "vehicle_id": vehicle.id
    }), 201


@app.route("/api/bookings", methods=["GET"])
def get_bookings():
    bookings = ServiceBooking.query.order_by(ServiceBooking.id).all()

    return jsonify([
        {
            "id": b.id,
            "vehicle_id": b.vehicle_id,
            "registration_number": b.vehicle.registration_number,
            "service_type": b.service_type,
            "scheduled_date": b.scheduled_date.isoformat(),
            "status": b.status
        }
        for b in bookings
    ])


@app.route("/api/bookings", methods=["POST"])
def create_booking():
    data = request.get_json(silent=True) or {}

    try:
        vehicle_id = int(data["vehicle_id"])
        service_type = data["service_type"].strip()
        scheduled_date = date.fromisoformat(data["scheduled_date"])
    except (KeyError, TypeError, ValueError, AttributeError):
        return jsonify({
            "error": "Provide vehicle_id, service_type and scheduled_date (YYYY-MM-DD)"
        }), 400

    if not service_type:
        return jsonify({"error": "Service type is required"}), 400

    vehicle = db.session.get(Vehicle, vehicle_id)

    if vehicle is None:
        return jsonify({"error": "Vehicle not found"}), 404

    booking = ServiceBooking(
        vehicle_id=vehicle_id,
        service_type=service_type,
        scheduled_date=scheduled_date
    )

    db.session.add(booking)
    db.session.commit()

    return jsonify({
        "message": "Service booked successfully",
        "booking_id": booking.id
    }), 201


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
