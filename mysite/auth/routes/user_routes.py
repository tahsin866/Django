from django.views import View
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.forms import ModelForm
from django.contrib.auth import get_user_model

User = get_user_model()

# ModelForm for profile update
class ProfileUpdateForm(ModelForm):
    class Meta:
        model = User
        fields = ['name', 'email', 'phone', 'address', 'nid']

@method_decorator(csrf_exempt, name='dispatch')
class UserDashboardView(View):
    def get(self, request):
        user = getattr(request, 'jwt_user', None)
        if not user or user.get('user_type') not in ['madrasa', 'admin']:
            return JsonResponse({'detail': 'Access denied'}, status=403)
        try:
            u = User.objects.get(id=user['user_id'])
        except User.DoesNotExist:
            return JsonResponse({'detail': 'User not found'}, status=404)
        dashboard_data = {
            "message": f"Welcome to Dashboard, {u.name}",
            "user": {
                "id": u.id,
                "name": u.name,
                "email": u.email,
                "phone": u.phone,
                "user_type": u.user_type,
                "madrasha_name": getattr(u, 'madrasha_name', None),
                "madrasha_id": getattr(u, 'madrasha_id', None),
                "address": getattr(u, 'address', None),
                "is_active": u.is_active
            }
        }
        if u.user_type == "madrasa":
            dashboard_data["madrasa_info"] = {
                "madrasha_name": getattr(u, 'madrasha_name', None),
                "madrasha_id": getattr(u, 'madrasha_id', None),
                "stage": getattr(u, 'stage', None),
                "markaz_serial": getattr(u, 'markaz_serial', None),
                "mtype": getattr(u, 'mtype', None)
            }
        return JsonResponse(dashboard_data)

@method_decorator(csrf_exempt, name='dispatch')
class UserProfileView(View):
    def get(self, request):
        user = getattr(request, 'jwt_user', None)
        if not user:
            return JsonResponse({'detail': 'Access denied'}, status=403)
        try:
            u = User.objects.get(id=user['user_id'])
        except User.DoesNotExist:
            return JsonResponse({'detail': 'User not found'}, status=404)
        return JsonResponse({
            "id": u.id,
            "name": u.name,
            "email": u.email,
            "phone": u.phone,
            "user_type": u.user_type,
            "address": getattr(u, 'address', None),
            "nid": getattr(u, 'nid', None),
            "madrasha_name": getattr(u, 'madrasha_name', None),
            "madrasha_id": getattr(u, 'madrasha_id', None),
            "is_active": u.is_active,
            "created_at": getattr(u, 'created_at', None),
            "updated_at": getattr(u, 'updated_at', None)
        })

    def put(self, request):
        user = getattr(request, 'jwt_user', None)
        if not user:
            return JsonResponse({'detail': 'Access denied'}, status=403)
        try:
            u = User.objects.get(id=user['user_id'])
        except User.DoesNotExist:
            return JsonResponse({'detail': 'User not found'}, status=404)
        import json
        data = json.loads(request.body)
        form = ProfileUpdateForm(data, instance=u)
        if form.is_valid():
            # Email/phone uniqueness check
            email = data.get('email')
            phone = data.get('phone')
            if email and User.objects.filter(email=email).exclude(id=u.id).exists():
                return JsonResponse({'detail': 'Email already exists'}, status=400)
            if phone and User.objects.filter(phone=phone).exclude(id=u.id).exists():
                return JsonResponse({'detail': 'Phone number already exists'}, status=400)
            form.save()
            return JsonResponse({"message": "Profile updated successfully"})
        return JsonResponse({"detail": "Invalid data", "errors": form.errors}, status=400)

@method_decorator(csrf_exempt, name='dispatch')
class MadrasaInfoView(View):
    def get(self, request):
        user = getattr(request, 'jwt_user', None)
        if not user or user.get('user_type') != 'madrasa':
            return JsonResponse({'detail': 'Access denied'}, status=403)
        try:
            u = User.objects.get(id=user['user_id'])
        except User.DoesNotExist:
            return JsonResponse({'detail': 'User not found'}, status=404)
        return JsonResponse({
            "madrasha_info": {
                "madrasha_name": getattr(u, 'madrasha_name', None),
                "madrasha_id": getattr(u, 'madrasha_id', None),
                "stage": getattr(u, 'stage', None),
                "markaz_serial": getattr(u, 'markaz_serial', None),
                "mtype": getattr(u, 'mtype', None),
                "thana": getattr(u, 'thana', None),
                "post": getattr(u, 'post', None)
            }
        })

@method_decorator(csrf_exempt, name='dispatch')
class UserSettingsView(View):
    def get(self, request):
        user = getattr(request, 'jwt_user', None)
        if not user:
            return JsonResponse({'detail': 'Access denied'}, status=403)
        return JsonResponse({
            "user_id": user['user_id'],
            "notification_preferences": {
                "email_notifications": True,
                "sms_notifications": False,
                "push_notifications": True
            },
            "privacy_settings": {
                "profile_visibility": "private",
                "show_phone": False,
                "show_email": False
            }
        })

@method_decorator(csrf_exempt, name='dispatch')
class UserActivityView(View):
    def get(self, request):
        user = getattr(request, 'jwt_user', None)
        if not user:
            return JsonResponse({'detail': 'Access denied'}, status=403)
        return JsonResponse({
            "user_id": user['user_id'],
            "recent_activities": [
                {
                    "action": "Profile updated",
                    "timestamp": "2025-01-27T10:30:00Z",
                    "ip_address": "192.168.1.1"
                },
                {
                    "action": "Login",
                    "timestamp": "2025-01-27T09:15:00Z",
                    "ip_address": "192.168.1.1"
                }
            ]
        })