from django.db import IntegrityError
from django.contrib.auth.hashers import make_password, check_password
from auth.repositories.user_repository import UserRepository

class UserService:
    @staticmethod
    def signup_logic(request: dict):
        fields = [
            'name', 'email', 'user_type', 'phone', 'nid', 'brn', 'address', 'profile_image',
            'is_active', 'email_verified_at', 'password', 'created_at', 'updated_at',
            'admin_designation', 'nid_no', 'mobile_no', 'madrasha_id', 'remember_token',
            'custom_code', 'thana', 'post', 'madrasha_name', 'markaz_serial', 'stage', 'mtype'
        ]
        user_data = {field: request.get(field, None) for field in fields}

        # ENUM value check
        if user_data['user_type'] not in ['admin', 'madrasa']:
            user_data['user_type'] = 'madrasa'

        # Ensure is_active is boolean
        if 'is_active' in user_data:
            if user_data['is_active'] in [1, '1', 'true', True]:
                user_data['is_active'] = True
            else:
                user_data['is_active'] = False

        # Hash password before saving
        if user_data['password']:
            user_data['password'] = make_password(user_data['password'])

        try:
            user = UserRepository.create_user(user_data)
        except IntegrityError as e:
            if 'email' in str(e):
                raise Exception({"email": "এই ইমেইলটি ইতিমধ্যে ব্যবহৃত হয়েছে"})
            elif 'phone' in str(e):
                raise Exception({"phone": "এই মোবাইল নম্বরটি ইতিমধ্যে ব্যবহৃত হয়েছে"})
            else:
                raise Exception("রেজিস্ট্রেশন ব্যর্থ হয়েছে")
        return user

    @staticmethod
    def signin_logic(request):
        user = UserRepository.get_user_by_phone_or_email(request.get('phone_or_email'))
        if not user or not check_password(request.get('password'), user.password):
            return None, None
        # Return user and user_type for redirect logic
        return user, user.user_type