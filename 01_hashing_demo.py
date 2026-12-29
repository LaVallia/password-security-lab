import hashlib

# Fictional employee passwords
password_a = "Password123"
password_b = "Password123"

# Generate SHA-256 hashes
hash_a = hashlib.sha256(password_a.encode()).hexdigest()
hash_b = hashlib.sha256(password_b.encode()).hexdigest()

# Display results
print("Employee A hash:", hash_a)
print("Employee B hash:", hash_b)

print("Do the hashes match?", hash_a == hash_b)
