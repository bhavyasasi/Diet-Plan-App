from django.contrib.auth.backends import ModelBackend
from Dietapp.models import User


class EmailBackend(ModelBackend):
    def authenticate(self, request, username = None, password = None, **kwargs):
        try:
            #this line searches for a user in the User database table whose email matches the value stored in username.
            user_instance=User.objects.get(email=username)
            if user_instance.check_password(password):
                return user_instance

        except:
            return None


class PhoneBackend(ModelBackend):
    def authenticate(self, request, username = None, password = None, **kwargs):
        try:
            user_instance=User.objects.get(phone=username)
            if user_instance.check_password(password):
                return user_instance

        except:
            return None

        