from flask import Blueprint,request,jsonify
from models import User
from extensions import db,redis_client
from.utils import generate_token
from .validator import is_valid_email, is_valid_phone, is_valid_password, is_valid_name
from datetime import datetime, timezone
from flask_jwt_extended import jwt_required, get_jwt,get_jwt_identity
from flask import make_response
import bcrypt


# for routing
auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/bobcheck", methods=["GET"])
def change():
    user = User.query.filter_by(email="bob@restaurant.com").first()
    password= "Bob@1234"
    user.set_password(password)
    db.session.commit()
    print("Done BOB")
    return "Hello WOrld"


# signup api
@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()
    name = data.get("name", "").strip()
    phone_number = data.get("phone_number", "").strip()
    email = data.get("email", "").strip()
    password = data.get("password", "").strip()
    role = data.get("role", "").strip().lower()
    

    # to check whether user has mentioned all the details
    if not all([name, phone_number, email, password, role]):
        return jsonify({"error": "All fields are required"}), 400
    
    # role validation

    if role not in ["customer", "restaurant_owner"]:
        return jsonify({"error": "Role must be either 'customer' or 'restaurant_owner'"}), 400

    
    # field-specific validation
    if not is_valid_name(name):
        return jsonify({"error": "Invalid name format"}), 400
    if not is_valid_phone(phone_number):
        return jsonify({"error": "Phone number must be 10 digits"}), 400
    if not is_valid_email(email):
        return jsonify({"error": "Invalid email format"}), 400
    if not is_valid_password(password):
        return jsonify({"error": "Password must be at least 8 characters"}), 400
    
    

    # email should not be duplicate
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Email already exists"}), 400
    

    # phone number should not be duplicate
    if User.query.filter_by(phone_number=phone_number).first():
        return jsonify({"error": "Phone number already exists"}), 400
    
    # creating user in the database

    user = User(name=name, phone_number=phone_number, email=email, role=role)
    user.set_password(password) # generating hash

    db.session.add(user)
    db.session.commit()

    token = generate_token(user)

    response = make_response(jsonify({"message": "User created successfully"}), 201)
    response.set_cookie(
        "access_token",
        token,
        httponly=True, # prevents JS access  
        samesite="Lax",  # CSRF protection
        secure=False    # Set to True if HTTPS
    )
    return response

# login api
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email", "").strip()
    password = data.get("password", "").strip()

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400
    
    if not is_valid_email(email):
        return jsonify({"error": "Invalid email format"}), 400
    
    user = User.query.filter_by(email=email).first() # finding the user by email

    if not user or not user.check_password(password):
        return jsonify({"error": "Invalid email or password"}), 401
    
    token = generate_token(user)
    response = make_response(jsonify({"message": "Login successful"}), 200)
    response.set_cookie(
        "access_token",
        token,
        httponly=True,
        samesite="Lax", # helps to transfer cookie easily when the site is cross origin
        secure=False
    )
    return response


# logout api
@auth_bp.route("/logout", methods=["POST"])
@jwt_required(locations=["cookies"]) # checks whether the token is created by the server or not
# jwt_required by default check for the token in authorisation header so we have to change the location
def logout():
    jti = get_jwt()["jti"] # unique token ID
    exp_timestamp = get_jwt()["exp"] # Expiry time of token

    

    now = datetime.now(timezone.utc)
    ttl = exp_timestamp - int(now.timestamp())

    redis_client.setex(jti, ttl, "revoked") 

    response = make_response(jsonify({"message": "Successfully logged out"}), 200)
    response.delete_cookie("access_token")
    print("hello world",response)
    return response

# to check whether the user is customer or restaurant_owner
@auth_bp.route("/me", methods=["GET"])
@jwt_required(locations=["cookies"])
def get_current_user():
   
    user_id = int(get_jwt_identity())
    claims = get_jwt()
    
    user = User.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify({
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "role": user.role
    }), 200

# reset password

@auth_bp.route("/reset-password", methods=["POST"])
@jwt_required(locations=["cookies"])
def reset_password():
    user_id = get_jwt_identity()
    data = request.get_json()
    new_password = data.get("new_password")

    if not new_password or not is_valid_password(new_password):
        return jsonify({"error": "Password must be strong"}), 400
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    user.set_password(new_password)
    db.session.commit()

    return jsonify({"message": "Password updated successfully"}), 200

    

