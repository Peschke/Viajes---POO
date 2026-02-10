import hashlib
import os

def hash_password(password, salt=None):
    if salt is None:
        salt = os.urandom(16)  # Genera una sal aleatoria de 16 bytes
    else:
        salt = salt.encode('utf-8')
    # Combina la contraseña y la sal antes de hashear
    password_hash = hashlib.sha256(salt + password.encode('utf-8')).hexdigest()
    return password_hash, salt.hex()

def verify_password(password, stored_password_hash, salt):
    # Recalcula el hash de la contraseña con la misma sal
    new_password_hash = hashlib.sha256(bytes.fromhex(salt) + password.encode('utf-8')).hexdigest()
    # Compara el hash calculado con el hash almacenado
    return new_password_hash == stored_password_hash