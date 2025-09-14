from rest_framework import generics, permissions
from django.contrib.auth import get_user_model
from .serializers import UserSerializer

User = get_user_model()


class IsAdminOrSuperuser(permissions.BasePermission):
    """Allow only Admins or Superusers"""

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ["admin", "superuser"]


class IsSelfOrAdmin(permissions.BasePermission):
    """Allow user to edit their own profile OR Admins/Superusers"""

    def has_object_permission(self, request, view, obj):
        if request.user.role in ["admin", "superuser"]:
            return True
        return obj == request.user


class UserListCreateView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminOrSuperuser]


class UserRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsSelfOrAdmin]