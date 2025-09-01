from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model
from django.db import connection
import bcrypt

User = get_user_model()

class EmailOrPhoneBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        if not username or not password:
            return None
            
        user = None
        with connection.cursor() as cursor:
            try:
                cursor.execute("SELECT id, email, phone, password, user_type, is_active, name FROM users WHERE LOWER(email) = LOWER(%s) OR phone = %s", [username, username])
                row = cursor.fetchone()
                if row:
                    user_id, email, phone, db_password, user_type, is_active, name = row
                    
                    if not is_active:
                        return None
                    
                    # Check password (bcrypt hash verification)
                    if bcrypt.checkpw(password.encode('utf-8'), db_password.encode('utf-8')):
                        # Create or get Django user
                        try:
                            user = User.objects.get(email=email)
                        except User.DoesNotExist:
                            # Create new Django user based on custom users table data
                            user = User.objects.create_user(
                                username=email,
                                email=email,
                                password=password
                            )
                        
                        # Store user_type in session
                        if request is not None:
                            request.session['user_type'] = user_type
                        
                        # Attach user_type to user object
                        user.user_type = user_type
                        return user
            except Exception as e:
                print(f"Authentication error: {e}")
                return None
        return None
