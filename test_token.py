from app.core.token import create_access_token, verify_access_token

# Generate token
token = create_access_token(data={"sub":"1"})

print("Generated token:", token)

# Verify valid token
user_id = verify_access_token(token)
print("Verified user ID:", user_id)

# Verify invalid token
invalid_user = verify_access_token("invalid.token.value")
print("Invalid token result:", invalid_user)