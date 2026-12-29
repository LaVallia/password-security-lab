import hashlib
import secrets

# Two employees with identical passwords
password_a = "Password123"
password_b = "Password123"

# Generate unique random salts
salt_a = secrets.token_hex(16)
salt_b = secrets.token_hex(16)

# Combine each salt with its password before hashing
hash_a = hashlib.sha256(
    (salt_a + password_a).encode()
).hexdigest()

hash_b = hashlib.sha256(
    (salt_b + password_b).encode()
).hexdigest()

# Display results
print("Employee A salt:", salt_a)
print("Employee B salt:", salt_b)

print("Employee A hash:", hash_a)
print("Employee B hash:", hash_b)

print("Do the hashes match?", hash_a == hash_b)
