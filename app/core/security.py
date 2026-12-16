from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()


# Hash a plain-text password
def hash_password(password: str) -> str:
    return password_hash.hash(password)

'''Important: Hashing is not encryption. You cannot reverse a password hash to recover the original password.'''

# Verify a password against its stored hash
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)