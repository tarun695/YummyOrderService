from extensions import db, bcrypt
from datetime import datetime, timezone


class User(db.Model):
    __tablename__ = "user"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone_number = db.Column(db.String(15), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    role = db.Column(db.String(20), nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)

    # Relationship with restaurant
    restaurants = db.relationship("Restaurant", back_populates="owner")

    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f"<User {self.email} ({self.role})>"


class Restaurant(db.Model):
    __tablename__ = "restaurant"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(255), nullable=False)
    phone_number = db.Column(db.String(15), nullable=False)
    email = db.Column(db.String(120), nullable=True)
    owner_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    rating = db.Column(db.Float, default=0.0)
    is_active = db.Column(db.Boolean, default=True)
    opening_hours = db.Column(db.String(100), nullable=True)
    image_url = db.Column(db.String(500), nullable=True) 
    delivery_time_estimate = db.Column(db.Integer, nullable=True) 
    minimum_order_amount = db.Column(db.Float, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))

    # Relationships
    owner = db.relationship("User", back_populates="restaurants")
    cuisines = db.relationship("Cuisine", secondary="restaurant_cuisine", back_populates="restaurants")
    menu_items = db.relationship("Menu", back_populates="restaurant")

    def __repr__(self):
        return f"<Restaurant {self.name}>"


class Cuisine(db.Model):
    __tablename__ = "cuisine"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)

    # Relationships
    restaurants = db.relationship("Restaurant", secondary="restaurant_cuisine", back_populates="cuisines")
    menu_items = db.relationship("Menu", back_populates="cuisine")  

    def __repr__(self):
        return f"<Cuisine {self.name}>"


class RestaurantCuisine(db.Model):
    __tablename__ = "restaurant_cuisine"
    id = db.Column(db.Integer, primary_key=True)
    restaurant_id = db.Column(db.Integer, db.ForeignKey("restaurant.id"), nullable=False)
    cuisine_id = db.Column(db.Integer, db.ForeignKey("cuisine.id"), nullable=False)


class Menu(db.Model):
    __tablename__ = "menu"

    id = db.Column(db.Integer, primary_key=True)
    restaurant_id = db.Column(db.Integer, db.ForeignKey("restaurant.id"), nullable=False)
    cuisine_id = db.Column(db.Integer, db.ForeignKey("cuisine.id"), nullable=False)  # NEW
    item_name = db.Column(db.String(150), nullable=False)
    description = db.Column(db.String(255), nullable=True)
    price = db.Column(db.Float, nullable=False)
    is_available = db.Column(db.Boolean, default=True)
    image_url = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))
    discount_percentage = db.Column(db.Float, default=0.0) # discount offered
    is_special = db.Column(db.Boolean, default=False) # today's special
    dietary_restriction_id = db.Column(db.Integer, db.ForeignKey("dietary_restrictions.id"), nullable=True)

    # Relationships
    restaurant = db.relationship("Restaurant", back_populates="menu_items")
    cuisine = db.relationship("Cuisine", back_populates="menu_items") 
    dietary_restriction = db.relationship("DietaryRestriction", backref="menu_items") 

    def __repr__(self):
        return f"<MenuItem {self.item_name} - {self.restaurant.name} ({self.cuisine.name})>"
    

class Order(db.Model):
    __tablename__ = "order"

    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    restaurant_id = db.Column(db.Integer, db.ForeignKey("restaurant.id"), nullable=False)
    status = db.Column(db.String(20), default="Pending") 
    total_amount = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))


    customer = db.relationship("User", backref="orders")
    restaurant = db.relationship("Restaurant", backref="orders")
    items = db.relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")

class OrderItem(db.Model):
    __tablename__ = "order_item"

    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("order.id"), nullable=False)
    menu_item_id = db.Column(db.Integer, db.ForeignKey("menu.id"), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)

    order = db.relationship("Order", back_populates="items")
    menu_item = db.relationship("Menu")

class FavoriteRestaurant(db.Model):
    __tablename__ = "favorite_restaurants"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    restaurant_id = db.Column(db.Integer, db.ForeignKey("restaurant.id"), nullable=False)

    user = db.relationship("User", backref="favorite_restaurants", lazy=True)
    restaurant = db.relationship("Restaurant", backref="favorited_by", lazy=True)

class FavoriteMenuItem(db.Model):
    __tablename__ = "favorite_menu_items"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    menu_item_id = db.Column(db.Integer, db.ForeignKey("menu.id"), nullable=False)

    user = db.relationship("User", backref="favorite_menu_items", lazy=True)
    menu_item = db.relationship("Menu", backref="favorited_by", lazy=True)


class DietaryRestriction(db.Model):
    __tablename__ = "dietary_restrictions"

    id = db.Column(db.Integer, primary_key=True)
    restriction = db.Column(db.String(50), nullable=False, unique=True)

class UserDietaryRestriction(db.Model):
    __tablename__ = "user_dietary_restrictions"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    restriction_id = db.Column(db.Integer, db.ForeignKey("dietary_restrictions.id"), nullable=False)

    user = db.relationship("User", backref="dietary_restrictions", lazy=True)
    restriction = db.relationship("DietaryRestriction", backref="users", lazy=True)

class RestaurantReview(db.Model):
    __tablename__ = "restaurant_reviews"

    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    restaurant_id = db.Column(db.Integer, db.ForeignKey("restaurant.id"), nullable=False)
    rating = db.Column(db.Float, nullable=False)  # rating 1–5
    review = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))

    # Relationships
    customer = db.relationship("User", backref="restaurant_reviews", lazy=True)
    restaurant = db.relationship("Restaurant", backref="reviews", lazy=True)


class MenuItemReview(db.Model):
    __tablename__ = "menu_item_review"

    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    menu_item_id = db.Column(db.Integer, db.ForeignKey("menu.id"), nullable=False)
    rating = db.Column(db.Float, nullable=False)
    review = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))

    customer = db.relationship("User", backref="menu_item_reviews")
    menu_item = db.relationship("Menu", backref="reviews")

class Feedback(db.Model):
    __tablename__ = "feedback"
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    restaurant_id = db.Column(db.Integer, db.ForeignKey("restaurant.id"), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))

    customer = db.relationship("User", backref="feedbacks")
    restaurant = db.relationship("Restaurant", backref="feedbacks")



    

    

