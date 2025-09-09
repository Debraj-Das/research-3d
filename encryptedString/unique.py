import jwt
import json

def get_unique_jwt_signature(json_data, secret_key):
    """
    Creates a JWT from a JSON object and returns the unique signature part.

    Args:
        json_data (dict): The dictionary to encode.
        secret_key (str): The secret key for signing the JWT.

    Returns:
        str: The unique signature part of the JWT.
    """
    try:
        # Step 1: Serialize the JSON data, ensuring sorted keys for consistency
        # This makes sure the same dictionary always produces the same JSON string
        serialized_json = json.dumps(json_data, sort_keys=True)

        # Step 2: Encode the serialized JSON into a JWT
        # The 'sub' (subject) claim is used to hold the unique data
        token = jwt.encode({"sub": serialized_json}, secret_key, algorithm="HS256")

        # Step 3: Extract the unique signature part
        # A JWT is 'header.payload.signature'
        # The signature is the third part, separated by '.'
        signature = token.split('.')[2]

        return signature

    except Exception as e:
        print(f"An error occurred: {e}")
        return None

# Example usage
secret_key = "your_super_secret_key"

json_obj_1 = {"name": "Alice", "age": 30, "city": "New York"}
json_obj_2 = {"age": 30, "city": "New York", "name": "Alice"}
json_obj_3 = {"name": "Bob", "age": 25, "city": "Los Angeles"}

# The first two objects are logically the same, so they should produce the same signature
unique_id_1 = get_unique_jwt_signature(json_obj_1, secret_key)
unique_id_2 = get_unique_jwt_signature(json_obj_2, secret_key)
unique_id_3 = get_unique_jwt_signature(json_obj_3, secret_key)

print(f"Unique ID for json_obj_1: {unique_id_1}")
print(f"Unique ID for json_obj_2: {unique_id_2}")
print(f"Unique ID for json_obj_3: {unique_id_3}")

print("\nDo unique_id_1 and unique_id_2 match?", unique_id_1 == unique_id_2)
print("Do unique_id_1 and unique_id_3 match?", unique_id_1 == unique_id_3)


print(f"length of the unique_id_1 is {len(unique_id_1)}")
print(f"length of the unique_id_2 is {len(unique_id_2)}")
print(f"length of the unique_id_3 is {len(unique_id_3)}")
