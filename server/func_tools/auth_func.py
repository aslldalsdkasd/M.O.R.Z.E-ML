from passlib.context import CryptContext

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')

def hashed_password(password):
    return pwd_context.hash(password)

def verify_password(hash_pass, plain_pass):
    return pwd_context.verify(plain_pass, hash_pass)

