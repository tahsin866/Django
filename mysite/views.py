from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login
from django.conf import settings
from django.http import JsonResponse
import jwt
from datetime import datetime, timedelta
import json

@method_decorator(csrf_exempt, name='dispatch')
class SigninView(View):
    def options(self, request, *args, **kwargs):
        response = JsonResponse({'detail': 'CORS preflight'})
        response["Access-Control-Allow-Origin"] = "*"
        response["Access-Control-Allow-Methods"] = "POST, OPTIONS"
        response["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
        return response

    def post(self, request):
        data = json.loads(request.body.decode('utf-8'))
        username = data.get('email') or data.get('phone') or data.get('phone_or_email')
        password = data.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            user_type = request.session.get('user_type', 'admin')
            payload = {
                'user_id': user.id,
                'email': user.email,
                'user_type': user_type,
                'exp': datetime.utcnow() + timedelta(hours=1)
            }
            token = jwt.encode(payload, settings.SECRET_KEY, algorithm='HS256')
            if user_type == 'admin':
                dashboard_url = '/AdminDashboard'
            elif user_type == 'madrasa':
                dashboard_url = '/dashboard'
            else:
                dashboard_url = '/login'
            response = JsonResponse({'success': True, 'access_token': token, 'user_type': user_type, 'redirect': dashboard_url})
        else:
            response = JsonResponse({'success': False, 'detail': 'Invalid credentials'}, status=401)
        response["Access-Control-Allow-Origin"] = "*"
        response["Access-Control-Allow-Methods"] = "POST, OPTIONS"
        response["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
        return response
from django.http import JsonResponse
from django.contrib.auth.models import User
from .decorators import admin_required, madrasa_required

@admin_required
def admin_dashboard_api(request):
    return JsonResponse({'message': 'Admin Dashboard Data', 'user_type': 'admin'})

@madrasa_required
def madrasa_dashboard_api(request):
    return JsonResponse({'message': 'Madrasa Dashboard Data', 'user_type': 'madrasa'})

def users_api(request):
    users = User.objects.all().values('id', 'username', 'email')
    return JsonResponse(list(users), safe=False)
