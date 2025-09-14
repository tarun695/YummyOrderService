from app import create_app        # app is created here
from extensions import db  # db instance
from models import Menu

app = create_app()

with app.app_context():
    momos = Menu.query.get(15)
    if momos:
        momos.id = 1
        db.session.commit()
        print("Updated Veg Momos ID from 15 → 1 successfully!")
    else:
        print("Menu item with id=15 not found.")
