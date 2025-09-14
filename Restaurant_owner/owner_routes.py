from flask import Blueprint,jsonify,request
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from auth.validator import is_valid_email, is_valid_phone, is_valid_password, is_valid_name,is_valid_restaurant_name,is_valid_cuisine_name,is_valid_menu_item_name,is_valid_price,is_valid_url
from models import Restaurant,Cuisine,Menu,Order,OrderItem,User,Feedback
from extensions import db
import re
from cloudinary.uploader import upload as cloudinary_upload
import cloudinary
owner_bp = Blueprint("owner", __name__)

# register a new restaurant
@owner_bp.route("/restaurants", methods=["POST"])
@jwt_required(locations=["cookies"])
def register_restaurant():
    claims = get_jwt()
    if claims["role"] != "restaurant_owner":
        return jsonify({"error": "Only restaurant owners can register restaurants"}), 403
    owner_id = int(get_jwt_identity())
    

    name = request.form.get("name", "").strip()
    location = request.form.get("location", "").strip()
    phone_number = request.form.get("phone_number", "").strip()
    email = request.form.get("email", "").strip() if request.form.get("email") else None
    opening_hours = request.form.get("opening_hours", "").strip()
    delivery_time_estimate = request.form.get("delivery_time_estimate")
    minimum_order_amount = request.form.get("minimum_order_amount")
    cuisines = request.form.get("cuisines", "").split(",") 

    # handle image file

    image_url = None
    if "image" in request.files:
        file = request.files["image"]
        if file and file.filename != "":
            upload_result = cloudinary.uploader.upload(file)
            image_url = upload_result.get("secure_url")

    if not name or not is_valid_name(name):
        return jsonify({"error": "Invalid restaurant name"}), 400

    if not location:
        return jsonify({"error": "Location is required"}), 400

    if not phone_number or not is_valid_phone(phone_number):
        return jsonify({"error": "Invalid phone number"}), 400

    if email and not is_valid_email(email):
        return jsonify({"error": "Invalid email"}), 400

    if not isinstance(cuisines, list) or len(cuisines) == 0:
        return jsonify({"error": "At least one cuisine is required"}), 400

   
    
    # to prevent duplicates
    existing = Restaurant.query.filter_by(name=name, location=location, owner_id=owner_id).first()
    if existing:
        return jsonify({"error": "You already registered this restaurant"}), 400
    
    
    restaurant = Restaurant(
        name=name,
        location=location,
        phone_number=phone_number,
        email=email,
        opening_hours=opening_hours,
        delivery_time_estimate=delivery_time_estimate,
        minimum_order_amount=minimum_order_amount,
        owner_id=owner_id,
        is_active=True,
        rating=0.0
    )
    if image_url:
        restaurant.image_url = image_url 
    db.session.add(restaurant)
    

    for cuisine_name in cuisines:
        cuisine_name = cuisine_name.strip().title()
        if not cuisine_name:
            continue

        cuisine = Cuisine.query.filter_by(name=cuisine_name).first()
        if not cuisine:
            cuisine = Cuisine(name=cuisine_name)
            db.session.add(cuisine)

        restaurant.cuisines.append(cuisine)  # SQLAlchemy handles restaurant_cuisine

    db.session.commit()

    return jsonify({
        "message": "Restaurant registered successfully",
        "restaurant": {
            "id": restaurant.id,
            "name": restaurant.name,
            "location": restaurant.location,
            "phone_number": restaurant.phone_number,
            "email": restaurant.email,
            "opening_hours": restaurant.opening_hours,
            "delivery_time_estimate": restaurant.delivery_time_estimate,
            "minimum_order_amount": restaurant.minimum_order_amount,
            "cuisines": [c.name for c in restaurant.cuisines],
            "image_url": restaurant.image_url
        }
    }), 201



# update restaurant details
@owner_bp.route("/restaurants/update", methods=["PUT"])
@jwt_required(locations=["cookies"])
def update_restaurant():
    claims = get_jwt()
    if claims["role"] != "restaurant_owner":
        return jsonify({"error": "Only restaurant owners can update restaurants"}), 403
    
    owner_id = int(get_jwt_identity())

    
    if request.content_type.startswith("multipart/form-data"):
        
        data = request.form
        file = request.files.get("image")
    else:
        
        data = request.get_json()
        file = None

    restaurant_id = data.get("restaurant_id")
    if not restaurant_id:
        return jsonify({"error": "restaurant_id is required"}), 400

    
    restaurant = Restaurant.query.filter_by(id=restaurant_id, owner_id=owner_id).first()
    if not restaurant:
        return jsonify({"error": "Restaurant not found or unauthorized"}), 404

    
    if "name" in data and data.get("name").strip():
        restaurant.name = data.get("name").strip()

    if "location" in data and data.get("location").strip():
        restaurant.location = data.get("location").strip()

    if "phone_number" in data and data.get("phone_number").strip():
        restaurant.phone_number = data.get("phone_number").strip()

    if "email" in data and data.get("email").strip():
        restaurant.email = data.get("email").strip()

    if "opening_hours" in data and data.get("opening_hours").strip():
        restaurant.opening_hours = data.get("opening_hours").strip()

    if "delivery_time_estimate" in data:
        restaurant.delivery_time_estimate = data.get("delivery_time_estimate")

    if "minimum_order_amount" in data:
        restaurant.minimum_order_amount = data.get("minimum_order_amount")

    
    if file:
        try:
            upload_result = cloudinary.uploader.upload(file)
            restaurant.image_url = upload_result.get("secure_url")
        except Exception as e:
            return jsonify({"error": f"Image upload failed: {str(e)}"}), 500

    db.session.commit()

    return jsonify({
        "message": "Restaurant updated successfully",
        "restaurant": {
            "id": restaurant.id,
            "name": restaurant.name,
            "location": restaurant.location,
            "phone_number": restaurant.phone_number,
            "email": restaurant.email,
            "opening_hours": restaurant.opening_hours,
            "delivery_time_estimate": restaurant.delivery_time_estimate,
            "minimum_order_amount": restaurant.minimum_order_amount,
            "image_url": restaurant.image_url
        }
    }), 200


# add menu items to a restaurant

@owner_bp.route("/menu", methods=["POST"])
@jwt_required(locations=["cookies"])
def add_menu_item():
    claims = get_jwt()
    if claims["role"] != "restaurant_owner":
        return jsonify({"error": "Only restaurant owners can add menu items"}), 403
    
    owner_id = int(get_jwt_identity())
    
    # for cloudinary images
    if request.content_type.startswith("multipart/form-data"):
        data = request.form
        file = request.files.get("image")  # file input
    else:
        return jsonify({"error": "Request must be multipart/form-data"}), 400

    restaurant_name = data.get("restaurant_name")
    cuisine_name = data.get("cuisine_name")
    item_name = data.get("item_name")
    description = data.get("description", "")
    price = float(data.get("price")) if data.get("price") else None
    image_url = data.get("image_url", "").strip() if data.get("image_url") else None
    location = data.get("location")

    discount_percentage = float(data.get("discount_percentage")) if data.get("discount_percentage") else 0.0
    is_special = data.get("is_special", "false").lower() == "true"


    if not restaurant_name or not is_valid_restaurant_name(restaurant_name):
        return jsonify({"error": "Invalid restaurant name"}), 400
    if not cuisine_name or not is_valid_cuisine_name(cuisine_name):
        return jsonify({"error": "Invalid cuisine name"}), 400
    if not item_name or not is_valid_menu_item_name(item_name):
        return jsonify({"error": "Invalid item name"}), 400
    if not is_valid_price(price):
        return jsonify({"error": "Invalid price"}), 400
    if image_url and not is_valid_url(image_url):
        return jsonify({"error": "Invalid image URL"}), 400
    
    if discount_percentage is not None and (discount_percentage < 0 or discount_percentage > 100):
        return jsonify({"error": "Discount must be between 0 and 100"}), 400
    
    if not isinstance(is_special, bool):
        return jsonify({"error": "is_special must be a boolean"}), 400
    
    restaurant = Restaurant.query.filter_by(
        name=restaurant_name,
        location=location,
        owner_id=owner_id
    ).first()

    if not restaurant:
        return jsonify({"error": "Restaurant not found or not owned by you"}), 404

    cuisine = Cuisine.query.filter_by(name=cuisine_name).first()

    if not cuisine:
        return jsonify({"error": "Cuisine not found"}), 404
    
    # upload image to cloudinary
    
    if file:
        
        try:
            print("hello world")
            upload_result = cloudinary_upload(file, folder="menu_items")
            
            if isinstance(upload_result, dict) and "secure_url" in upload_result:
                image_url = upload_result["secure_url"]
            else:
                return jsonify({"error": "Cloudinary did not return secure_url"}), 500
        except Exception as e:
            return jsonify({"error": f"Image upload failed: {str(e)}"}), 500

    
    menu_item = Menu(
        restaurant_id=restaurant.id,
        cuisine_id=cuisine.id,
        item_name=item_name,
        description=description,
        price=price,
        image_url=image_url if image_url else None,
        is_available=True,
        discount_percentage=discount_percentage,
        is_special=is_special
    )

    print("Final image_url to save:", image_url)

    db.session.add(menu_item)
    db.session.commit()

    return jsonify({"message": "Menu item added successfully", "menu_item_id": menu_item.id}), 201

# delete a menu item from a restaurant

@owner_bp.route("/menu/delete", methods=["DELETE"])
@jwt_required(locations=["cookies"])
def delete_menu_item():
    claims = get_jwt()
    if claims["role"] != "restaurant_owner":
        return jsonify({"error": "Only restaurant owners can delete menu items"}), 403
    
    owner_id = int(get_jwt_identity())
    data = request.get_json()

    restaurant_name = data.get("restaurant_name")
    location = data.get("location")
    item_name = data.get("item_name")

    if not restaurant_name or not location or not item_name:
        return jsonify({"error": "Restaurant name, location, and item name are required"}), 400
    
    restaurant = Restaurant.query.filter_by(
        name=restaurant_name,
        location=location,
        owner_id=owner_id
    ).first()

    if not restaurant:
        return jsonify({"error": "Restaurant not found"}), 404
    
    menu_item = Menu.query.filter_by(
        restaurant_id=restaurant.id,
        item_name=item_name
    ).first() # a particular item in a particular restaurant will be unique

    if not menu_item:
        return jsonify({"error": "Menu item not found"}), 404
    
    db.session.delete(menu_item)
    db.session.commit()

    return jsonify({"message": f"Menu item '{item_name}' deleted successfully"}), 200


# updating menu item of a restaurant

@owner_bp.route("/menu/update", methods=["PUT"])
@jwt_required(locations=["cookies"])
def update_menu_item():
    claims = get_jwt()
    if claims["role"] != "restaurant_owner":
        return jsonify({"error": "Only restaurant owners can update menu items"}), 403

    owner_id = int(get_jwt_identity())

    # Handle FormData (for image upload) OR JSON
    if request.content_type and request.content_type.startswith("multipart/form-data"):
        data = request.form
        file = request.files.get("image")
    else:
        data = request.get_json() or {}
        file = None

    # --- Required fields ---
    restaurant_name = data.get("restaurant_name")
    location = data.get("location")
    old_item_name = data.get("old_item_name")

    if not restaurant_name or not location or not old_item_name:
        return jsonify({"error": "Restaurant name, location, and old item name are required"}), 400

    # --- Optional fields with conversion ---
    new_item_name = data.get("new_item_name", "").strip() if data.get("new_item_name") else None
    description = data.get("description", "").strip() if data.get("description") else None

    # Convert price
    price = data.get("price")
    if price:
        try:
            price = float(price)
            if price <= 0:
                return jsonify({"error": "Price must be a positive number"}), 400
        except ValueError:
            return jsonify({"error": "Price must be a number"}), 400
    else:
        price = 10

    # Convert availability
    is_available = data.get("is_available")
    if is_available is not None:
        is_available = str(is_available).lower() in ["true", "1", "yes"]

    # Image URL if provided instead of file
    image_url = data.get("image_url", "").strip() if data.get("image_url") else None
    if image_url and not re.match(r"^(http|https)://", image_url):
        return jsonify({"error": "Invalid image URL"}), 400

    # Convert discount percentage
    discount_percentage = data.get("discount_percentage")
    if discount_percentage:
        try:
            discount_percentage = float(discount_percentage)
        except ValueError:
            return jsonify({"error": "Discount must be a number"}), 400
    else:
        discount_percentage = 10

    if discount_percentage < 0 or discount_percentage > 100:
        return jsonify({"error": "Discount must be between 0 and 100"}), 400

    # Convert is_special
    is_special = data.get("is_special")
    if is_special is not None:
        is_special = str(is_special).lower() in ["true", "1", "yes"]

    # --- Find restaurant ---
    restaurant = Restaurant.query.filter_by(
        name=restaurant_name, location=location, owner_id=owner_id
    ).first()

    if not restaurant:
        return jsonify({"error": "Restaurant not found or unauthorized"}), 404

    # --- Find menu item ---
    menu_item = Menu.query.filter_by(
        restaurant_id=restaurant.id, item_name=old_item_name
    ).first()

    if not menu_item:
        return jsonify({"error": "Menu item not found"}), 404

    # --- Handle image upload ---
    if file:
        try:
            upload_result = cloudinary_upload(file, folder="menu_items")
            menu_item.image_url = upload_result["secure_url"]
        except Exception as e:
            return jsonify({"error": f"Image upload failed: {str(e)}"}), 500

    # --- Update fields ---
    if new_item_name:
        menu_item.item_name = new_item_name
    if description:
        menu_item.description = description
    if price is not None:
        menu_item.price = price
    if is_available is not None:
        menu_item.is_available = is_available
    if image_url:
        menu_item.image_url = image_url
    if discount_percentage is not None:
        menu_item.discount_percentage = discount_percentage
    if is_special is not None:
        menu_item.is_special = is_special

    db.session.commit()

    return jsonify({
        "message": "Menu item updated successfully",
        "updated_item": {
            "id": menu_item.id,
            "name": menu_item.item_name,
            "description": menu_item.description,
            "price": menu_item.price,
            "is_available": menu_item.is_available,
            "image_url": menu_item.image_url,
            "discount_percentage": menu_item.discount_percentage,
            "is_special": menu_item.is_special
        }
    }), 200




# Orders of a particular restaurant owner
@owner_bp.route("/orders", methods=["GET"])
@jwt_required(locations=["cookies"])
def get_owner_orders():
    claims = get_jwt()
    if claims["role"] != "restaurant_owner":
        return jsonify({"error": "Only restaurant owners can view their orders"}), 403

    owner_id = int(get_jwt_identity())

    # fetch all restaurants owned by this owner
    restaurants = Restaurant.query.filter_by(owner_id=owner_id).all()
    if not restaurants:
        return jsonify({"orders": []}), 200

    restaurant_ids = [r.id for r in restaurants]

    # fetch orders belonging to these restaurants
    orders = Order.query.filter(Order.restaurant_id.in_(restaurant_ids)).all()

    result = []
    for order in orders:
        customer = User.query.get(order.customer_id)
        restaurant = Restaurant.query.get(order.restaurant_id)

        items = []
        for oi in order.items:
            menu_item = oi.menu_item
            if not menu_item:   
                continue
            items.append({
                "item_name": menu_item.item_name,
                "description": menu_item.description,
                "price": oi.price,
                "quantity": oi.quantity,
                "image_url": menu_item.image_url
            })

        result.append({
            "order_id": order.id,
            "status": order.status,
            "total_amount": order.total_amount,
            "created_at": order.created_at.isoformat(),
            "customer": {
                "name": customer.name if customer else "Unknown",
                "email": customer.email if customer else "Unknown"
            },
            "restaurant": {
                "id": restaurant.id,
                "name": restaurant.name,
                "location": restaurant.location
            },
            "items": items
        })

    return jsonify({"orders": result}), 200



# updating the status of the order
@owner_bp.route("/orders/<int:order_id>/status", methods=["PATCH"])
@jwt_required(locations=["cookies"])
def update_order_status(order_id):
    claims = get_jwt()
    if claims["role"] != "restaurant_owner":
        return jsonify({"error": "Only restaurant owners can update orders"}), 403
    owner_id = int(get_jwt_identity())
    data = request.get_json()
    new_status = data.get("status")

    if not new_status:
        return jsonify({"error": "Status is required"}), 400
    
    valid_statuses = ["Pending", "Preparing", "Delivered", "Completed"]

    if new_status not in valid_statuses:
        return jsonify({"error": f"Invalid status. Allowed: {valid_statuses}"}), 400
    
    # finding the order
    order = Order.query.get(order_id)
    if not order:
        return jsonify({"error": "Order not found"}), 404
    
    # for checking whether the owner owns this restaurant
    restaurant = Restaurant.query.filter_by(id=order.restaurant_id, owner_id=owner_id).first()
    if not restaurant:
        return jsonify({"error": "You are not authorized to update this order"}), 403
    
    if order.status in ["Delivered", "Completed"]:
        return jsonify({
            "error": f"Order is already marked as '{order.status}' and cannot be updated further."
        }), 400
    
    order.status = new_status
    db.session.commit()

    return jsonify({
        "message": f"Order {order.id} status updated to {new_status}",
        "order_id": order.id,
        "status": order.status
    }), 200

# owner can view feedbacks
@owner_bp.route("/feedback/<int:restaurant_id>", methods=["GET"])
@jwt_required(locations=["cookies"])
def view_feedback(restaurant_id):
    claims = get_jwt()
    if claims["role"] != "restaurant_owner":
        return jsonify({"error": "Only restaurant owners can update orders"}), 403
    owner_id = int(get_jwt_identity())

    restaurant = Restaurant.query.filter_by(id=restaurant_id, owner_id=owner_id).first()
    if not restaurant:
        return jsonify({"error": "Restaurant not found or unauthorized"}), 404

    feedbacks = [{"customer": f.customer.name, "message": f.message, "created_at": f.created_at} 
                 for f in restaurant.feedbacks]

    return jsonify({"feedbacks": feedbacks}), 200


    



        

