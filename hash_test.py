from werkzeug.security import generate_password_hash, check_password_hash

# NEVER use a real password in examples
password = "ExamplePass123!"          # pretend this came from a signup form

# Step 1: create a hash to store in the database
stored_hash = generate_password_hash(password)
print("Stored hash:")
print(stored_hash)
print()

# Step 2: try checking the *correct* password
is_correct = check_password_hash(stored_hash, "ExamplePass123!")
print("Correct password matches?", is_correct)

# Step 3: try checking a *wrong* password
is_wrong = check_password_hash(stored_hash, "WrongPass999!")
print("Wrong password matches?", is_wrong)