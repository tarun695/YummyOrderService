import re

def is_valid_email(email):
    return re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email)

def is_valid_phone(phone):
    return re.match(r"^\d{10}$", phone) 

def is_valid_name(name):
    return re.match(r"^[A-Za-z ]+$", name)

def is_valid_password(password):
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):         
        return False
    if not re.search(r"[a-z]", password): 
        return False
    if not re.search(r"\d", password):     
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):  
        return False
    
    return True

def is_valid_restaurant_name(name):
    return re.match(r"^[A-Za-z0-9 ]+$", name)

def is_valid_cuisine_name(name):
    return re.match(r"^[A-Za-z ]+$", name)

def is_valid_menu_item_name(name):
    return re.match(r"^[A-Za-z0-9 ]+$", name)

def is_valid_price(price):
    try:
        return float(price) > 0
    except:
        return False
    
def is_valid_url(url):
    return re.match(r"^https?://[^\s]+$", url)