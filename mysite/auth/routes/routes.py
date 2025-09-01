
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.hashers import make_password, check_password
from django.utils.decorators import method_decorator
from django.views import View
from django.conf import settings
import jwt
import uuid
from datetime import datetime, timedelta
import os
import base64

# Utility functions
def create_access_token(data, expires_delta=None):
    expire = datetime.utcnow() + (expires_delta if expires_delta else timedelta(minutes=15))
    data.update({"exp": expire, "jti": str(uuid.uuid4())})
    token = jwt.encode(data, settings.SECRET_KEY, algorithm="HS256")
    return token

def verify_password(plain_password, hashed_password):
    return check_password(plain_password, hashed_password)

def get_password_hash(password):
    return make_password(password)

@method_decorator(csrf_exempt, name='dispatch')
class SignupView(View):
    def post(self, request):
        import json
        body = json.loads(request.body)
        madrasha_verified = body.get("madrasha_verified", False)
        if not madrasha_verified:
            return JsonResponse({"redirect": "/MadrashaCheck", "detail": "Madrasha verification required."}, status=403)
        # User creation logic here
        # user = UserService.signup_logic(body)
        # access_token = create_access_token({"sub": str(user.id)}, timedelta(minutes=60))
        return JsonResponse({
            "success": True,
            "user_id": 1,  # Replace with user.id
            "access_token": "token",  # Replace with access_token
            "token_type": "bearer",
            "redirect": "/dashboard"
        })

@method_decorator(csrf_exempt, name='dispatch')
class LogoutView(View):
    def post(self, request):
        auth_header = request.META.get("HTTP_AUTHORIZATION")
        if not auth_header or not auth_header.lower().startswith("bearer "):
            return JsonResponse({"success": False, "detail": "No token provided", "redirect": "/"})
        token = auth_header.split(" ")[1]
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
            jti = payload.get("jti")
            exp = payload.get("exp")
            # blacklist_token(jti, exp)
        except jwt.JWTError:
            pass
        return JsonResponse({"success": True, "redirect": "/"})

@method_decorator(csrf_exempt, name='dispatch')
class DashboardView(View):
    def get(self, request):
        # current_user = get_current_user(request)
        user_type = "admin"  # Replace with current_user.get("user_type")
        if user_type == "admin":
            return JsonResponse({"message": "Redirecting to Admin Dashboard", "redirect": "/AdminDashboard"})
        elif user_type == "madrasa":
            return JsonResponse({"message": "Welcome to Madrasa Dashboard"})
        else:
            return JsonResponse({"message": "Welcome to Dashboard"})

# Similar for signin, madrasha_check etc.



