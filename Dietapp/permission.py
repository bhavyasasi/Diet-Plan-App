from rest_framework.permissions import BasePermission

class HasProfile(BasePermission):
    message="User must need a profile"
    def has_permission(self, request, view):
        if request.user.is_authenticated:
            try:
                if request.user.user_profile:
                    return True
                else:
                    return False
            except:
                return False