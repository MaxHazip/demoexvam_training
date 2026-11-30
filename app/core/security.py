from pwdlib import PasswordHash

PASSWORDHASH = PasswordHash.recommended()

def get_password_hash(
    plain_password: str
):

    return PASSWORDHASH.hash(plain_password)

