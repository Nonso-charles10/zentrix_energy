from flask import Blueprint, request, jsonify

api_bp = Blueprint("api", __name__)

@api_bp.route("/quote", methods=["POST"])
def submit_quote():
    data = request.get_json() or request.form
    name = data.get("name")
    phone = data.get("phone")
    package = data.get("package", "Custom")

    if not name or not phone:
        return jsonify({"status": "error", "message": "Name and phone number are required."}), 400

    # Here you would integrate with your CRM, database, or email service
    return jsonify({
        "status": "success",
        "message": f"Thank you {name}! A Zentrix solar engineer will call {phone} shortly regarding the {package} plan."
    })
