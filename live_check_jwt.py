import jwt


def make_token(user):
    return jwt.encode({"sub": user}, "my-hardcoded-signing-secret", algorithm="HS256")
