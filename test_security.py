from app.core.security import create_access_token
import jwt
from app.core.config import settings

# إنشاء Token تجريبي
token = create_access_token({
    "sub": "1",
    "username": "gouda"
})

print("Token created successfully!")
print("Token exists:", bool(token))

# قراءة بيانات Token للتحقق من محتواه
payload = jwt.decode(
    token,
    settings.SECRET_KEY,
    algorithms=[settings.ALGORITHM]
)

print("User ID:", payload["sub"])
print("Username:", payload["username"])
print("Expiration exists:", "exp" in payload)