from django.contrib.auth import get_user_model

User = get_user_model()

class UserRepository:
    @staticmethod
    def create_user(user_data: dict):
        user = User.objects.create(**user_data)
        return user

    @staticmethod
    def get_user_by_phone_or_email(phone_or_email: str):
        try:
            return User.objects.get(phone=phone_or_email)
        except User.DoesNotExist:
            try:
                return User.objects.get(email=phone_or_email)
            except User.DoesNotExist:
                return None

    @staticmethod
    def get_user_by_id(user_id: int):
        try:
            return User.objects.get(id=user_id)
        except User.DoesNotExist:
            return None

    @staticmethod
    def get_user_by_email(email: str):
        try:
            return User.objects.get(email=email)
        except User.DoesNotExist:
            return None

    @staticmethod
    def get_user_by_phone(phone: str):
        try:
            return User.objects.get(phone=phone)
        except User.DoesNotExist:
            return None

    @staticmethod
    def update_user(user_id: int, user_data: dict):
        user = UserRepository.get_user_by_id(user_id)
        if not user:
            return None
        for k, v in user_data.items():
            setattr(user, k, v)
        user.save()
        return user

    @staticmethod
    def deactivate_user(user_id: int):
        user = UserRepository.get_user_by_id(user_id)
        if not user:
            return False
        user.is_active = False
        user.save()
        return True

    @staticmethod
    def activate_user(user_id: int):
        user = UserRepository.get_user_by_id(user_id)
        if not user:
            return False
        user.is_active = True
        user.save()
        return True

    @staticmethod
    def get_users_by_role(user_type: str, limit: int = 100, offset: int = 0):
        return User.objects.filter(user_type=user_type)[offset:offset+limit]

    @staticmethod
    def get_active_users(limit: int = 100, offset: int = 0):
        return User.objects.filter(is_active=True)[offset:offset+limit]