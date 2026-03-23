#utility func might be used in password thing

from passlib.context import CryptContext

passwd_context= CryptContext(
    schemes=['bcrypt'] #algo u will use for hash
)

def generate_passwd_hash(password:str)->str:
    hash = passwd_context.hash(password)

    return hash

def verify_password(password:str,hash:str)->bool:
    return passwd_context.verify(password,hash)