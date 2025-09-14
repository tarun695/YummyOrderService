from extensions import db, bcrypt
from app import create_app
from models import User, Restaurant, Cuisine, RestaurantCuisine, Menu,DietaryRestriction
from datetime import datetime, timezone
import random

app = create_app()

with app.app_context():
    
    


    # users
    owner1 = User(
        name="Alice Owner",
        phone_number="9998887770",
        email="alice@restaurant.com",
        role="restaurant_owner"
    )
    owner1.set_password("Alice@123")

    owner2 = User(
        name="Bob Owner",
        phone_number="9998887771",
        email="bob@restaurant.com",
        role="restaurant_owner"
    )
    owner2.set_password("Bob@123")

    customer1 = User(
        name="Charlie Customer",
        phone_number="8887776660",
        email="charlie@gmail.com",
        role="customer"
    )
    customer1.set_password("Charlie@123")

    customer2 = User(
        name="Daisy Customer",
        phone_number="8887776661",
        email="daisy@gmail.com",
        role="customer"
    )
    customer2.set_password("Daisy@123")

    db.session.add_all([owner1, owner2, customer1, customer2])
    db.session.commit()

    # cuisines

    chinese = Cuisine(name="Chinese")
    indian = Cuisine(name="Indian")
    italian = Cuisine(name="Italian")
    american = Cuisine(name="American")
    mughlai = Cuisine(name="Mughlai")
    street_food = Cuisine(name="Street Food")
    fast_food = Cuisine(name="Fast Food")

    db.session.add_all([chinese, indian, italian, american, mughlai, street_food, fast_food])
    db.session.commit()

    

    # restaurants
    r1 = Restaurant(
        name="Golden Dragon",
        location="Kamla Nagar, Delhi",
        phone_number="1112223333",
        email="goldendragon@gmail.com",
        owner_id=owner1.id,
        rating=4.3,
        opening_hours="10:00 AM - 11:00 PM",
        delivery_time_estimate=30,
        minimum_order_amount=200.0
    )

    r2 = Restaurant(
        name="California Burrito",
        location="Kamla Nagar, Delhi",
        phone_number="4445556666",
        email="caliburrito@gmail.com",
        owner_id=owner2.id,
        rating=4.7,
        opening_hours="11:00 AM - 10:00 PM",
        delivery_time_estimate=25,
        minimum_order_amount=150.0
    )

    r3 = Restaurant(
        name="Spice Haven",
        location="Kamla Nagar, Delhi",
        phone_number="5556667777",
        email="spicehaven@gmail.com",
        owner_id=owner1.id,
        rating=4.5,
        opening_hours="9:00 AM - 10:00 PM",
        delivery_time_estimate=35,
        minimum_order_amount=180.0
    )

    r4 = Restaurant(
        name="Taste of Italy",
        location="Kamla Nagar, Delhi",
        phone_number="7778889999",
        email="tasteofitaly@gmail.com",
        owner_id=owner2.id,
        rating=4.6,
        opening_hours="12:00 PM - 11:00 PM",
        delivery_time_estimate=40,
        minimum_order_amount=200.0,
        
    )

    r5 = Restaurant(
        name="Green Leaf Cafe",
        location="Kamla Nagar, Delhi",
        phone_number="9990001111",
        email="greenleafcafe@gmail.com",
        owner_id=owner1.id,
        rating=4.2,
        opening_hours="8:00 AM - 9:00 PM",
        delivery_time_estimate=25,
        minimum_order_amount=150.0
    )

    r6 = Restaurant(
        name="Pizza Hut",
        location="Kamla Nagar, Delhi",
        phone_number="2223334444",
        email="pizzahut.kamla@gmail.com",
        owner_id=owner1.id,
        rating=4.4,
        opening_hours="11:00 AM - 11:00 PM",
        delivery_time_estimate=30,
        minimum_order_amount=250.0
    )

    r7 = Restaurant(
        name="Domino's",
        location="Kamla Nagar, Delhi",
        phone_number="3334445555",
        email="dominos.kamla@gmail.com",
        owner_id=owner2.id,
        rating=4.6,
        opening_hours="10:30 AM - 10:30 PM",
        delivery_time_estimate=25,
        minimum_order_amount=200.0
    )

    r8 = Restaurant(
        name="KFC",
        location="Kamla Nagar, Delhi",
        phone_number="4445556666",
        email="kfc.kamla@gmail.com",
        owner_id=owner1.id,
        rating=4.5,
        opening_hours="11:00 AM - 10:00 PM",
        delivery_time_estimate=35,
        minimum_order_amount=300.0
    )

    r9 = Restaurant(
        name="Subway",
        location="Kamla Nagar, Delhi",
        phone_number="5556667777",
        email="subway.kamla@gmail.com",
        owner_id=owner2.id,
        rating=4.3,
        opening_hours="9:00 AM - 9:00 PM",
        delivery_time_estimate=20,
        minimum_order_amount=150.0
    )

    r10 = Restaurant(
        name="Burger King",
        location="Kamla Nagar, Delhi",
        phone_number="6667778888",
        email="burgerking.kamla@gmail.com",
        owner_id=owner1.id,
        rating=4.7,
        opening_hours="10:00 AM - 11:00 PM",
        delivery_time_estimate=30,
        minimum_order_amount=200.0
    )

    db.session.add_all([r1, r2, r3, r4, r5, r6, r7, r8, r9, r10])
    db.session.commit()

    # restaurant-cuisine

    rc1 = RestaurantCuisine(restaurant_id=r1.id, cuisine_id=chinese.id)  # Golden Dragon → Chinese
    rc2 = RestaurantCuisine(restaurant_id=r1.id, cuisine_id=indian.id)   # Golden Dragon → Indian
    rc3 = RestaurantCuisine(restaurant_id=r2.id, cuisine_id=italian.id)  # California Burrito → Italian
    rc4 = RestaurantCuisine(restaurant_id=r3.id, cuisine_id=indian.id)    # Spice Haven → Indian
    rc5 = RestaurantCuisine(restaurant_id=r4.id, cuisine_id=italian.id)   # Taste of Italy → Italian
    rc6 = RestaurantCuisine(restaurant_id=r5.id, cuisine_id=indian.id)    # Green Leaf Cafe → Indian
    rc7 = RestaurantCuisine(restaurant_id=r6.id, cuisine_id=italian.id)   # Pizza Hut → Italian
    rc8 = RestaurantCuisine(restaurant_id=r7.id, cuisine_id=italian.id)   # Domino's → Italian
    rc9 = RestaurantCuisine(restaurant_id=r8.id, cuisine_id=american.id)  # KFC → American
    rc10 = RestaurantCuisine(restaurant_id=r9.id, cuisine_id=american.id) # Subway → American
    rc11 = RestaurantCuisine(restaurant_id=r10.id, cuisine_id=american.id) # Burger King → American

    db.session.add_all([rc1, rc2, rc3, rc4, rc5, rc6, rc7, rc8, rc9, rc10, rc11])
    db.session.commit()

    # menu
    m1 = Menu(
    restaurant_id=r1.id,
    cuisine_id=chinese.id,
    item_name="Veg Momos",
    description="Steamed dumplings stuffed with veggies",
    price=120.0,
    is_available=True,
    image_url="https://via.placeholder.com/100"
    )

    m2 = Menu(
        restaurant_id=r1.id,
        cuisine_id=indian.id,
        item_name="Chilli Paneer",
        description="Cottage cheese tossed with capsicum & spices",
        price=220.0,
        is_available=True,
        image_url="https://via.placeholder.com/100"
    )

    m3 = Menu(
        restaurant_id=r2.id,
        cuisine_id=italian.id,
        item_name="Chicken Burrito",
        description="Grilled chicken with rice, beans & salsa",
        price=350.0,
        is_available=True,
        image_url="https://via.placeholder.com/100"
    )

    m4 = Menu(
        restaurant_id=r2.id,
        cuisine_id=italian.id,
        item_name="Veg Quesadilla",
        description="Cheesy quesadilla stuffed with vegetables",
        price=280.0,
        is_available=True,
        image_url="https://via.placeholder.com/100"
    )

    m5 = Menu(
        restaurant_id=r3.id,
        cuisine_id=indian.id,
        item_name="Butter Chicken",
        description="Tender chicken cooked in creamy tomato sauce",
        price=300.0,
        is_available=True,
        image_url="https://via.placeholder.com/100"
    )

    m6 = Menu(
        restaurant_id=r4.id,
        cuisine_id=italian.id,
        item_name="Margherita Pizza",
        description="Classic pizza with fresh tomatoes and mozzarella",
        price=400.0,
        is_available=True,
        image_url="https://via.placeholder.com/100"
    )

    m7 = Menu(
        restaurant_id=r5.id,
        cuisine_id=indian.id,
        item_name="Paneer Tikka",
        description="Grilled paneer marinated with spices",
        price=250.0,
        is_available=True,
        image_url="https://via.placeholder.com/100"
    )

    m8 = Menu(
        restaurant_id=r6.id,
        cuisine_id=italian.id,
        item_name="Pepperoni Pizza",
        description="Pizza topped with spicy pepperoni",
        price=450.0,
        is_available=True,
        image_url="https://via.placeholder.com/100"
    )

    m9 = Menu(
        restaurant_id=r7.id,
        cuisine_id=italian.id,
        item_name="Cheese Burst Pizza",
        description="Pizza with a gooey cheese-filled crust",
        price=500.0,
        is_available=True,
        image_url="https://via.placeholder.com/100"
    )

    m10 = Menu(
        restaurant_id=r8.id,
        cuisine_id=american.id,
        item_name="Fried Chicken",
        description="Crispy fried chicken pieces",
        price=350.0,
        is_available=True,
        image_url="https://via.placeholder.com/100"
    )

    m11 = Menu(
        restaurant_id=r9.id,
        cuisine_id=american.id,
        item_name="Turkey Sub",
        description="Sub sandwich with turkey and veggies",
        price=200.0,
        is_available=True,
        image_url="https://via.placeholder.com/100"
    )

    m12 = Menu(
        restaurant_id=r10.id,
        cuisine_id=american.id,
        item_name="Whopper Burger",
        description="Classic burger with beef patty and toppings",
        price=300.0,
        is_available=True,
        image_url="https://via.placeholder.com/100"
    )

    db.session.add_all([m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12])
    db.session.commit()


    print("✅ Users, Restaurants, Cuisines, and Menus (with cuisine_id) added successfully!")



restriction_ids = [1, 2, 3, 4, 5, 6, 7]

with app.app_context():
    for item in Menu.query.all():
        item.dietary_restriction_id = random.choice(restriction_ids)
        

    db.session.commit()
    print("Random dietary_restriction_id assigned to all menu items!")



