import pytest
from app import create_app
from extensions import db, bcrypt
from models import User, Restaurant, Menu, Order
from flask_jwt_extended import create_access_token

@pytest.fixture
def app():
    app = create_app()
    app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "JWT_COOKIE_SECURE": False
    })
    with app.app_context():
        db.create_all()

        # Create customer
        # customer = User(
        #     name="customer1",
        #     phone_number="9999990001",
        #     email="testcustomer@test.com",
        #     password_hash=bcrypt.generate_password_hash("custpass").decode("utf-8"),
        #     role="customer"
        # )
        # db.session.add(customer)
        # db.session.commit()

        # # Create restaurant owner
        # owner = User(
        #     name="owner1",
        #     phone_number="9999990002",
        #     email="owner@test.com",
        #     password_hash=bcrypt.generate_password_hash("ownerpass").decode("utf-8"),
        #     role="restaurant_owner"
        # )
        # db.session.add(owner)
        # db.session.commit()

        # # Create restaurant
        # restaurant = Restaurant(
        #     name="Test Restaurant",
        #     phone_number="8888880002",
        #     email="testrestaurant@test.com",
        #     location="Delhi",
        #     owner_id=owner.id
        # )
        # db.session.add(restaurant)
        # db.session.commit()

        # Create menu item for deletion test
        # menu_item = Menu(
        #     restaurant_id=1,
        #     cuisine_id=1,  # dummy cuisine
        #     item_name="DeleteMe",
        #     price=150
        # )
        # db.session.add(menu_item)
        # db.session.commit()

    yield app
    # with app.app_context():
    #     db.session.delete(customer)
    #     db.session.delete(owner)
    #     db.session.delete(restaurant)
    #     db.session.delete(menu_item)


@pytest.fixture
def client(app):
    return app.test_client()

def get_jwt(client, email, password):
    response = client.post("/api/auth/login", json={"email": email, "password": password})
    print("Login status:", response.status_code)
    print("Login response:", response.get_json())
    print("Headers:", response.headers)

    cookie_header = response.headers.get("Set-Cookie")
    assert cookie_header, f"Login failed for {email}, no cookie returned. Status {response.status_code}"
    return cookie_header.split(";")[0]


# ---------------------- TEST: GET RESTAURANTS ----------------------
def test_get_restaurants_by_location(client):
    jwt_cookie = get_jwt(client, "testcustomer@test.com", "custpass")
    response = client.get("/api/customer/restaurants?location=Delhi", headers={"Cookie": jwt_cookie})
    assert response.status_code == 200
    data = response.get_json()
    assert any(r["name"] == "Test Restaurant" for r in data["restaurants"])


# ---------------------- TEST: VIEW CUSTOMER PROFILE ----------------------
def test_get_profile(client):
    jwt_cookie = get_jwt(client, "testcustomer@test.com", "custpass")
    response = client.get("/api/customer/profile", headers={"Cookie": jwt_cookie})
    assert response.status_code == 200
    data = response.get_json()
    assert data["email"] == "testcustomer@test.com"

# ---------------------- TEST: DELETE MENU ITEM ----------------------
def test_delete_menu_item(client):
    jwt_cookie = get_jwt(client, "owner@test.com", "ownerpass")
    response = client.delete("/api/owner/menu/delete", json={
        "restaurant_name": "Test Restaurant",
        "location": "Delhi",
        "item_name": "DeleteMe"
    }, headers={"Cookie": jwt_cookie})
    assert response.status_code == 200
    assert "deleted successfully" in response.get_json()["message"]

# ---------------------- TEST: CUSTOMER CANNOT DELETE MENU ITEM ----------------------
def test_customer_cannot_delete_menu_item(client):
    jwt_cookie = get_jwt(client, "testcustomer@test.com", "custpass")
    response = client.delete("/api/owner/menu/delete", json={
        "restaurant_name": "Test Restaurant",
        "location": "Delhi",
        "item_name": "DeleteMe"
    }, headers={"Cookie": jwt_cookie})
    assert response.status_code == 403
    assert response.get_json()["error"] == "Only restaurant owners can delete menu items"
