from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
import redis

db = SQLAlchemy()
bcrypt = Bcrypt()
jwt = JWTManager()

redis_client = redis.Redis(
    host='redis-13854.crce206.ap-south-1-1.ec2.redns.redis-cloud.com',
    port=13854,
    decode_responses=True,
    username="default",
    password="xJjePw6nlhtYX0P98xpjEZMAFfMVO5vr",
)

# checking for token in redis blocked list
@jwt.token_in_blocklist_loader # this is a hook which automatically attaches this code to jwt_required
def check_if_token_revoked(jwt_header, jwt_payload):
    
    jti = jwt_payload["jti"] # unique token id 
    token_in_redis = redis_client.exists(jti) # tell whether the token id is in the redis database or not
    return token_in_redis  