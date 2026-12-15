"""
This files contains reusable function for hashing and verifying passwords.
"""
from pwdlib import PasswordHash

#Create a passeword hashing instance
password_hash = PasswordHash.recommended()
#.recommended(): A class method that automatically selects a recommended password-hashing configuration.

#Convert plain password into a secure hash
def hash_password(password: str) -> str:
    return password_hash.hash(password)

