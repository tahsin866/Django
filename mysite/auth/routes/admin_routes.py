
from django.views import View
from django.http import JsonResponse, HttpResponseNotAllowed
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.forms import ModelForm
from django.contrib.auth import get_user_model

User = get_user_model()

# ModelForm for user update
class UserUpdateForm(ModelForm):
    class Meta:
        model = User
        fields = ['name', 'email', 'phone', 'is_active', 'admin_designation']

@method_decorator(csrf_exempt, name='dispatch')
class AdminDashboardView(View):
    def get(self, request):
        # Only admin allowed
        user = getattr(request, 'jwt_user', None)
        if not user or user.get('user_type') != 'admin':
            return JsonResponse({'detail': 'Admin access required'}, status=403)
        # Query users
        admin_users = User.objects.filter(user_type='admin')[:5]
        madrasa_users = User.objects.filter(user_type='madrasa')[:5]
        active_users = User.objects.filter(is_active=True)[:10]
        return JsonResponse({
            "message": "Welcome to Admin Dashboard",
            "user": user,
            "stats": {
                "total_admin_users": admin_users.count(),
                "total_madrasa_users": madrasa_users.count(),
                "total_active_users": active_users.count()
            },
            "recent_users": [
                {
                    "id": u.id,
                    "name": u.name,
                    "email": u.email,
                    "user_type": u.user_type,
                    "is_active": u.is_active
                } for u in active_users[:5]
            ]
        })

@method_decorator(csrf_exempt, name='dispatch')
class UserListView(View):
    def get(self, request):
        user = getattr(request, 'jwt_user', None)
        if not user or user.get('user_type') != 'admin':
            return JsonResponse({'detail': 'Admin access required'}, status=403)
        user_type = request.GET.get('user_type')
        skip = int(request.GET.get('skip', 0))
        limit = int(request.GET.get('limit', 100))
        if user_type:
            users = User.objects.filter(user_type=user_type)[skip:skip+limit]
        else:
            users = User.objects.filter(is_active=True)[skip:skip+limit]
        data = [
            {
                "id": u.id,
                "name": u.name,
                "email": u.email,
                "user_type": u.user_type,
                "phone": u.phone,
                "is_active": u.is_active,
                "madrasha_name": getattr(u, 'madrasha_name', None),
                "admin_designation": getattr(u, 'admin_designation', None)
            } for u in users
        ]
        return JsonResponse(data, safe=False)

@method_decorator(csrf_exempt, name='dispatch')
class UserDetailView(View):
    def get(self, request, user_id):
        user = getattr(request, 'jwt_user', None)
        if not user or user.get('user_type') != 'admin':
            return JsonResponse({'detail': 'Admin access required'}, status=403)
        try:
            u = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return JsonResponse({'detail': 'User not found'}, status=404)
        data = {
            "id": u.id,
            "name": u.name,
            "email": u.email,
            "user_type": u.user_type,
            "phone": u.phone,
            "is_active": u.is_active,
            "madrasha_name": getattr(u, 'madrasha_name', None),
            "admin_designation": getattr(u, 'admin_designation', None)
        }
        return JsonResponse(data)

    def put(self, request, user_id):
        user = getattr(request, 'jwt_user', None)
        if not user or user.get('user_type') != 'admin':
            return JsonResponse({'detail': 'Admin access required'}, status=403)
        try:
            u = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return JsonResponse({'detail': 'User not found'}, status=404)
        import json
        data = json.loads(request.body)
        form = UserUpdateForm(data, instance=u)
        if form.is_valid():
            form.save()
            return JsonResponse({"message": "User updated successfully"})
        return JsonResponse({"detail": "Invalid data", "errors": form.errors}, status=400)

    def patch(self, request, user_id):
        user = getattr(request, 'jwt_user', None)
        if not user or user.get('user_type') != 'admin':
            return JsonResponse({'detail': 'Admin access required'}, status=403)
        try:
            u = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return JsonResponse({'detail': 'User not found'}, status=404)
        import json
        data = json.loads(request.body)
        activate = data.get('activate')
        if activate is not None:
            if user_id == user['user_id'] and not activate:
                return JsonResponse({'detail': 'Cannot deactivate your own account'}, status=400)
            u.is_active = activate
            u.save()
            return JsonResponse({"message": f"User {'activated' if activate else 'deactivated'} successfully", "user_id": user_id, "is_active": activate})
        return JsonResponse({"detail": "No status provided"}, status=400)

@method_decorator(csrf_exempt, name='dispatch')
class AdminProfileView(View):
    def get(self, request):
        user = getattr(request, 'jwt_user', None)
        if not user or user.get('user_type') != 'admin':
            return JsonResponse({'detail': 'Admin access required'}, status=403)
        return JsonResponse({"message": "Admin Profile", "user": user})

@method_decorator(csrf_exempt, name='dispatch')
class SystemStatsView(View):
    def get(self, request):
        user = getattr(request, 'jwt_user', None)
        if not user or user.get('user_type') != 'admin':
            return JsonResponse({'detail': 'Admin access required'}, status=403)
        admin_users = User.objects.filter(user_type='admin')
        madrasa_users = User.objects.filter(user_type='madrasa')
        active_users = User.objects.filter(is_active=True)
        total_users = admin_users.count() + madrasa_users.count()
        return JsonResponse({
            "total_users": total_users,
            "admin_users": admin_users.count(),
            "madrasa_users": madrasa_users.count(),
            "active_users": active_users.count(),
            "inactive_users": total_users - active_users.count()
        })
