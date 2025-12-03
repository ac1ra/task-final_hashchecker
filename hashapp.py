import hashlib
import os
import base64
import hmac

class HashPasswordClient:

    def __init__(self,raw_password,salt_length,stored) -> None:
        self.raw_password = raw_password,
        self.salt_length = salt_length,
        self.stored = stored

    def hash_password(raw_password:str, salt_length: int = 16)->str:
        salt = os.urandom(salt_length)
        iterations = 100_000

        password_bytes = raw_password.encode('utf-8')
        hash_bytes = hashlib.pbkdf2_hmac(
            hash_name = 'sha256',
            password = password_bytes,
            salt = salt,
            iterations = iterations
        )
        #code salt and hash for store
        salt_b64=base64.b64encode(salt).decode('utf-8')
        hash_b64=base64.b64encode(hash_bytes).decode('utf-8')
        
        return f"{salt_b64}${hash_b64}"
    
    def verify_password(raw_password:str, stored:str)-> bool:
        salt_b64, hash_b64 = stored.split('$')
        salt = base64.b64decode(salt_b64)
        original_hash=base64.b64decode(hash_b64)
        password_bytes = raw_password.encode('utf-8')


        new_hash=hashlib.pbkdf2_hmac(
            hash_name="sha256",
            password=password_bytes,
            salt=salt,
            iterations=100_000
        )

        return hmac.compare_digest(new_hash,original_hash)