from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required,get_jwt,get_jwt_identity
from models import Restaurant, Menu, Cuisine,Order,OrderItem,User,RestaurantReview,MenuItemReview,FavoriteMenuItem,FavoriteRestaurant,DietaryRestriction,UserDietaryRestriction,Feedback
from extensions import db
from auth.validator import is_valid_email, is_valid_phone, is_valid_password, is_valid_name
from datetime import datetime,timezone



customer_bp = Blueprint("customer", __name__)

# view all restaurant based on location

@customer_bp.route("/restaurants", methods=["GET"])
@jwt_required(locations=["cookies"])
def get_restaurants_by_location():
    print('hello world')
    claims = get_jwt()  # extract payload
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can access this API"}), 403
    
    location = request.args.get("location", "").strip()

    if not location:
        return jsonify({"error": "Location is required"}), 400
    
    restaurants = Restaurant.query.filter(
        Restaurant.location.ilike(f"%{location}%"),
        Restaurant.is_active == True
    ).all()

    result = []

    for r in restaurants:
        result.append({
            "id": r.id,
            "name": r.name,
            "location": r.location,
            "rating": r.rating,
            "delivery_time_estimate": r.delivery_time_estimate,
            "opening_hours": r.opening_hours,
            "image_url":r.image_url
    
            
        })

    return jsonify({"restaurants": result}), 200


# view all restaurants based on location + restaurant name

@customer_bp.route("/restaurants/search", methods=["GET"])
@jwt_required(locations=["cookies"])
def search_restaurant():
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can access this API"}), 403

    location = request.args.get("location", "").strip()
    name = request.args.get("name", "").strip()

    if not location or not name:
        return jsonify({"error": "Location and restaurant name are required"}), 400

    restaurants = Restaurant.query.filter(
        Restaurant.location.ilike(f"%{location}%"),
        Restaurant.name.ilike(f"%{name}%"),
        Restaurant.is_active == True
    ).all()

    if not restaurants:
        return jsonify({"message": "No restaurants found"}), 404

    result = []
    for r in restaurants:
        result.append({
            "id": r.id,
            "name": r.name,
            "location": r.location,
            "rating": r.rating,
            "delivery_time_estimate": r.delivery_time_estimate,
            "opening_hours": r.opening_hours,
            "cuisines": [c.name for c in r.cuisines],
            "image_url":r.image_url 
        })

    return jsonify({"restaurants": result}), 200

# view menu of a restaurant (id+location)

@customer_bp.route("/restaurants/<int:restaurant_id>/menu", methods=["GET"])
@jwt_required(locations=["cookies"])
def get_menu(restaurant_id):
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can access this API"}), 403

    
    restaurant = Restaurant.query.filter_by(id=restaurant_id).first()
    if not restaurant:
        return jsonify({"error": "Restaurant not found"}), 404

    # today's date

    today = datetime.now(timezone.utc).date()

   
    menu_items = Menu.query.filter_by(restaurant_id=restaurant.id).all()

    menu_list = []
    for item in menu_items:

        # counting the number of times a particular item has been ordered today
        order_count = (
            db.session.query(db.func.sum(OrderItem.quantity))
            .join(Order, Order.id == OrderItem.order_id)
            .filter(
                OrderItem.menu_item_id == item.id,
                db.func.date(Order.created_at) == today
            )
            .scalar() or 0
        )

        menu_list.append({
            "id": item.id, # id of the menu item
            "restaurant_id": restaurant.id, # id of restaurant
            "item_name": item.item_name,
            "description": item.description,
            "price": item.price,
            "is_available": item.is_available,
            "image_url": item.image_url,
            "is_special": item.is_special,
            "discount_percentage": item.discount_percentage,
            "mostly_ordered": order_count>10
        })

    result = {
        "restaurant": {
            "id": restaurant.id,
            "name": restaurant.name,
            "location": restaurant.location,
            "rating": restaurant.rating,
            "opening_hours": restaurant.opening_hours,
            "delivery_time_estimate": restaurant.delivery_time_estimate
        },
        "menu": menu_list
    }

    return jsonify(result), 200

# saving the orders in the database
#  data={"restaurant_id":1,"total": 680,"items": [
#     { "id": 1, "quantity": 2 },   // Veg Momos
#     { "id": 2, "quantity": 2 }    // Chilli Paneer
#   ]}

@customer_bp.route("/orders", methods=["POST"])
@jwt_required(locations=["cookies"])
def place_order():
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can place orders"}), 403
    
    customer_id = int(get_jwt_identity()) # for getting the customer id

    data = request.get_json()
    items = data.get("items", [])
    restaurant_id = data.get("restaurant_id")
    total = data.get("total")

    if not items or not restaurant_id:
        return jsonify({"error": "Invalid order data"}), 400
    
    # Create Order
    order = Order(
        customer_id=customer_id,
        restaurant_id=restaurant_id,
        total_amount=total,
        status="Pending"
    )
    db.session.add(order)
    db.session.commit()  # commit so order.id is available

    # Add order items

    for i in items:
        menu_item = Menu.query.get(i["id"])
        if not menu_item:
            continue
        order_item = OrderItem(
            order_id=order.id,
            menu_item_id=menu_item.id,
            quantity=i["quantity"],
            price=menu_item.price
        )
        db.session.add(order_item)

    db.session.commit()

    return jsonify({
        "message": "Order placed successfully",
        "order_id": order.id,
        "status": order.status
    }), 201


# viewing the order history of a customer

@customer_bp.route("/orders/history", methods=["GET"])
@jwt_required(locations=["cookies"])
def order_history():
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can view order history"}), 403
    
    customer_id = int(get_jwt_identity())
    search = request.args.get("search", "").lower()

    # fetching all the orders of the customer
    orders = Order.query.filter_by(customer_id=customer_id).all()

    result=[]
    for order in orders:

        restaurant = Restaurant.query.get(order.restaurant_id)
        items = OrderItem.query.filter_by(order_id=order.id).all()
    
        order_data = {
            "order_id": order.id,
            "restaurant_name": restaurant.name if restaurant else "Unknown",
            "total_amount": order.total_amount,
            "status": order.status,
            "created_at": order.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "items": [
                {
                    "item_name": Menu.query.get(i.menu_item_id).item_name,
                    "quantity": i.quantity,
                    "price": i.price
                }
                for i in items
            ]

        }

        if search:
            if (search in order_data["restaurant_name"].lower()) or \
               (search in order_data["status"].lower()) or \
               any(search in itm["item_name"].lower() for itm in order_data["items"]):
                result.append(order_data)

        else:
            result.append(order_data)


# viewing customer profile

@customer_bp.route("/profile", methods=["GET"])
@jwt_required(locations=["cookies"])
def get_profile():
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can access this API"}), 403
    
    user_id = int(get_jwt_identity())
    user = User.query.filter_by(id=user_id, role="customer").first()

    if not user:
        return jsonify({"error": "User not found"}), 404
    
    return jsonify({
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "phone": user.phone_number
    }), 200


# updating customer profile
@customer_bp.route("/updateprofile", methods=["PUT"])
@jwt_required(locations=["cookies"])
def update_profile():
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can update profile"}), 403

    user_id = int(get_jwt_identity())
    user = User.query.filter_by(id=user_id, role="customer").first()

    if not user:
        return jsonify({"error": "User not found"}), 404
    
    data = request.get_json()

    if "email" in data and data["email"].strip() != "":
        if not is_valid_email(data["email"]):
            return jsonify({"error": "Invalid email"}), 400
        user.email = data["email"]

    if "phone" in data and data["phone"].strip() != "":
        if not is_valid_phone(data["phone"]):
            return jsonify({"error": "Invalid phone number"}), 400
        user.phone_number = data["phone"]

    if "name" in data and data["name"].strip() != "":
        if not is_valid_name(data["name"]):
            return jsonify({"error": "Invalid name"}), 400
        user.name = data["name"]


    db.session.commit()

    return jsonify({
        "message": "Profile updated successfully",
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "phone": user.phone_number
        }
    }), 200

# review and ratings for a restaurant
@customer_bp.route("/restaurants/<int:restaurant_id>/review", methods=["POST"])
@jwt_required(locations=["cookies"])
def add_or_update_restaurant_review(restaurant_id):
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can add reviews"}), 403
    
    customer_id = int(get_jwt_identity())
    data = request.get_json()
    rating = data.get("rating")
    review_text = data.get("review", "")

    if not rating or not (1 <= rating <= 5):
        return jsonify({"error": "Rating must be between 1 and 5"}), 400
    
    restaurant = Restaurant.query.get(restaurant_id)
    if not restaurant:
        return jsonify({"error": "Restaurant not found"}), 404
    
    # if customer already reviewed

    review = RestaurantReview.query.filter_by(
        customer_id=customer_id, restaurant_id=restaurant_id
    ).first()

    if review:
        review.rating = rating
        review.review = review_text
        review.updated_at = datetime.now(timezone.utc)

    else:
        review = RestaurantReview(
            customer_id=customer_id,
            restaurant_id=restaurant_id,
            rating=rating,
            review=review_text
        )
        db.session.add(review)

    db.session.commit()

    # updating the average rating of the restaurant
    avg_rating = db.session.query(db.func.avg(RestaurantReview.rating)).filter_by(restaurant_id=restaurant_id).scalar()
    restaurant.rating = round(avg_rating, 1)
    db.session.commit()

    return jsonify({"message": "Review submitted successfully"}), 200

# viewing the reviews and rating of a restaurant

@customer_bp.route("/restaurants/<int:restaurant_id>/reviews", methods=["GET"])
@jwt_required(locations=["cookies"])
def get_restaurant_reviews(restaurant_id):
    restaurant = Restaurant.query.get(restaurant_id)
    if not restaurant:
        return jsonify({"error": "Restaurant not found"}), 404
    
    reviews = [
        {
            "customer": r.customer.name,
            "rating": r.rating,
            "review": r.review,
            "created_at": r.created_at.isoformat()
        }
        for r in restaurant.reviews
    ]

    return jsonify({
        "restaurant": {
            "id": restaurant.id,
            "name": restaurant.name,
            "avg_rating": restaurant.rating
        },
        "reviews": reviews
    }), 200


# reviews and ratings for a menu item

@customer_bp.route("/menu/<int:menu_item_id>/review", methods=["POST"])
@jwt_required(locations=["cookies"])
def add_or_update_menu_item_review(menu_item_id):
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can add reviews"}), 403

    customer_id = int(get_jwt_identity())
    data = request.get_json()
    rating = data.get("rating")
    review_text = data.get("review", "")

    # Validate rating
    if not rating or not (1 <= rating <= 5):
        return jsonify({"error": "Rating must be between 1 and 5"}), 400

    # Check if menu item exists
    menu_item = Menu.query.get(menu_item_id)
    if not menu_item:
        return jsonify({"error": "Menu item not found"}), 404

    # Check if customer already reviewed this item
    review = MenuItemReview.query.filter_by(
        customer_id=customer_id, menu_item_id=menu_item_id
    ).first()

    if review:
        review.rating = rating
        review.review = review_text
        review.updated_at = datetime.now(timezone.utc)
    else:
        review = MenuItemReview(
            customer_id=customer_id,
            menu_item_id=menu_item_id,
            rating=rating,
            review=review_text
        )
        db.session.add(review)

    db.session.commit()

    return jsonify({"message": "Menu item review submitted successfully"}), 201


# Viewing the reviews and ratings of a menu item
@customer_bp.route("/menu/<int:menu_item_id>/reviews", methods=["GET"])
def get_menu_item_reviews(menu_item_id):
    menu_item = Menu.query.get(menu_item_id)
    if not menu_item:
        return jsonify({"error": "Menu item not found"}), 404

    # Collect all reviews for this menu item
    reviews = [
        {
            "customer": r.customer.name,
            "rating": r.rating,
            "review": r.review,
            "created_at": r.created_at.isoformat()
        }
        for r in menu_item.reviews
    ]

    # Calculate average rating
    avg_rating = db.session.query(db.func.avg(MenuItemReview.rating)).filter_by(menu_item_id=menu_item_id).scalar()

    return jsonify({
        "menu_item": {
            "id": menu_item.id,
            "name": menu_item.item_name,
            "avg_rating": round(avg_rating or 0, 1)
        },
        "reviews": reviews
    }), 200

# storing the favourite menu, favourite restaurant, dietary restriction of a customer

@customer_bp.route("/favorites/menu_item", methods=["POST"])
@jwt_required(locations=["cookies"])
def add_favorite_menu_item():
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can add favorites"}), 403
    
    customer_id = int(get_jwt_identity())
    data = request.get_json()

    menu_item_id = data.get("menu_item_id")
    dietary_restriction = data.get("dietary_restriction")

    if not menu_item_id:
        return jsonify({"error": "menu_item_id is required"}), 400
    
    menu_item = Menu.query.get(menu_item_id)
    if not menu_item:
        return jsonify({"error": "Menu item not found"}), 404
    
    # Add to FavoriteMenuItem if not already added
    if not FavoriteMenuItem.query.filter_by(user_id=customer_id, menu_item_id=menu_item_id).first():
        fav_item = FavoriteMenuItem(user_id=customer_id, menu_item_id=menu_item_id)
        db.session.add(fav_item)

    # Add restaurant to FavoriteRestaurant if not already added
    restaurant_id = menu_item.restaurant_id
    if not FavoriteRestaurant.query.filter_by(user_id=customer_id, restaurant_id=restaurant_id).first():
        fav_rest = FavoriteRestaurant(user_id=customer_id, restaurant_id=restaurant_id)
        db.session.add(fav_rest)
    
    # Update user dietary restriction if provided
    if dietary_restriction:
        dr = DietaryRestriction.query.filter_by(restriction=dietary_restriction).first()
        if dr and not UserDietaryRestriction.query.filter_by(user_id=customer_id, restriction_id=dr.id).first():
            user_dr = UserDietaryRestriction(user_id=customer_id, restriction_id=dr.id)
            db.session.add(user_dr)

    db.session.commit()
    return jsonify({"message": "Menu item & restaurant added to favorites, dietary restriction updated!"}), 201

# Get all favorite restaurants

@customer_bp.route("/favrestaurants", methods=["GET"])
@jwt_required(locations=["cookies"])
def get_favorite_restaurants():
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can view favorites"}), 403
    
    user_id = int(get_jwt_identity())
    fav_restaurants = FavoriteRestaurant.query.filter_by(user_id=user_id).all()

    

    result = []
    for f in fav_restaurants:
        r = Restaurant.query.get(f.restaurant_id)
        if r:
            result.append({
                "id": r.id,
                "name": r.name,
                "location": r.location,
                "rating": r.rating,
                "delivery_time_estimate": r.delivery_time_estimate,
                "image_url": r.image_url
            })

    

    return jsonify({"favorite_restaurants": result}), 200

# get all favourite menu items

@customer_bp.route("/favmenu_items", methods=["GET"])
@jwt_required(locations=["cookies"])
def get_favorite_menu_items():
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can view favorites"}), 403

    user_id = int(get_jwt_identity())
    fav_items = FavoriteMenuItem.query.filter_by(user_id=user_id).all()

    result = []
    for f in fav_items:
        item = Menu.query.get(f.menu_item_id)
        if item:
            result.append({
                "id": item.id,
                "restaurant_id": item.restaurant_id,
                "item_name": item.item_name,
                "description": item.description,
                "price": item.price,
                "image_url": item.image_url
            })

    return jsonify({"favorite_menu_items": result}), 200

#  Get menu items based on user's dietary restrictions

@customer_bp.route("/favdietary_items", methods=["GET"])
@jwt_required(locations=["cookies"])
def get_menu_items_by_dietary():
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can view dietary menu items"}), 403

    user_id = int(get_jwt_identity())

    # get the actual restriction_ids linked to this user
    dietary_ids = [
        ud.restriction_id for ud in UserDietaryRestriction.query.filter_by(user_id=user_id).all()
    ]

    if not dietary_ids:
        return jsonify({"message": "No dietary restrictions set"}), 200

    # now filter menu items that match these restriction IDs
    menu_items = Menu.query.filter(Menu.dietary_restriction_id.in_(dietary_ids)).all()

    result = [
        {
            "id": item.id,
            "restaurant_id": item.restaurant_id,
            "item_name": item.item_name,
            "description": item.description,
            "price": item.price,
            "image_url": item.image_url,
        }
        for item in menu_items
    ]

    return jsonify({"dietary_menu_items": result}), 200


# viewing the order history of a particualr customer
@customer_bp.route("/orders", methods=["GET"])
@jwt_required(locations=["cookies"])
def get_customer_orders():
    claims = get_jwt()
    if claims["role"] != "customer":
        return jsonify({"error": "Only customers can view their orders"}), 403

    # get logged-in customer_id
    customer_id = int(get_jwt_identity())

    # fetch all orders for this customer
    orders = (
        Order.query.filter_by(customer_id=customer_id)
        .order_by(Order.id.desc())
        .all()
    )

    

    result = []
    for order in orders:
        restaurant = order.restaurant  # use relationship

        items = []
        order_items = OrderItem.query.filter_by(order_id=order.id).all()
        
        for oi in order_items:

            
            
            if not oi.menu_item:
                
                continue
            items.append({
                
                "item_name": oi.menu_item.item_name,
                "price": oi.price,
                "quantity": oi.quantity,
                
            })
        result.append({
            "order_id": order.id,
            "status": order.status,
            "restaurant": {
                "id": restaurant.id,
                "name": restaurant.name,
                "location": restaurant.location
            },
            "items": items
        })

    

    return jsonify({"orders": result}), 200

# submit feedback API
@customer_bp.route("/feedback", methods=["POST"])
@jwt_required(locations=["cookies"])
def submit_feedback():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    restaurant_name = data.get("restaurant_name")
    message = data.get("message")

    if not restaurant_name or not message:
        return jsonify({"error": "Restaurant name and feedback message are required"}), 400

    # find restaurant id
    restaurant = Restaurant.query.filter_by(name=restaurant_name).first()
    if not restaurant:
        return jsonify({"error": "Restaurant not found"}), 404

    feedback = Feedback(
        restaurant_id=restaurant.id,
        customer_id=user_id,  # assuming you track which customer submitted
        message=message
    )
    db.session.add(feedback)
    db.session.commit()

    return jsonify({"message": "Feedback submitted successfully"}), 201






    


    


















    
    






                        



    

                