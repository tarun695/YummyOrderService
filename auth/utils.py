from flask_jwt_extended import create_access_token

def generate_token(user):
    claims={
        "role": user.role,
         "email": user.email
    }
    return create_access_token(identity=str(user.id), additional_claims=claims) # here the payload is the id of user
