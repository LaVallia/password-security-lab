import hashlib
import secrets
import hmac

# Fictional employee password
password = "Password123"

# Generate a random 16-byte salt
salt = secrets.token_bytes(16)

# Set the computational work factor
iterations = 600000

# Generate a password hash using PBKDF2
stored_hash = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode(),
    salt,
    iterations
)

# Verify a submitted password
def verify_password(attempt):
    attempt_hash = hashlib.pbkdf2_hmac(
        "sha256",
        attempt.encode(),
        salt,
        iterations
    )

    return hmac.compare_digest(
        stored_hash, attempt_hash
    )

# Display test results
print("Stored salt:", salt.hex())
print("Stored hash:", stored_hash.hex())

print("Correct password:", verify_password("Password123"))
print("Incorrect password:", verify_password("WrongPassword"))
