from app.auth.jwt import create_access_token
token = create_access_token(
    {
        "sub":"ajith@gmail.com"

    }
)

print(token)