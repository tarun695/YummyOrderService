from datetime import timedelta
import cloudinary

class Config:
    SECRET_KEY="super-secret-key"
    SQLALCHEMY_DATABASE_URI = "sqlite:///food_ordering.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = "super-secret-jwt"
    JWT_TOKEN_LOCATION = ["cookies"] 
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
    JWT_ACCESS_COOKIE_NAME = "access_token" 
    JWT_COOKIE_CSRF_PROTECT = False # does not provide our cookies for CSRF

cloudinary.config(
    cloud_name="dl8gik3io",
    api_key="856314167168219",
    api_secret="zkX26z7kxb0KddFxG4cEYjvDb4Y"
)
