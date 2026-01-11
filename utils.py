# utils.py — Helper functions
# WHY?
# Logic that is not SQL
# Logic reused in many places



from werkzeug.security import generate_password_hash, check_password_hash

def hash_password(password):
    # convert plain password to hashed version
    return generate_password_hash(password)

def verify_password(hashed_password, plain_password):
    # compare hashed password with user input
    return check_password_hash(hashed_password, plain_password)
