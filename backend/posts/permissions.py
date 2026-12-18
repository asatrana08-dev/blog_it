from rest_framework import permissions


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Читать публикации может любой пользователь.
    Создавать, изменять и удалять — только администратор.
    """

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True

        return (
            request.user.is_authenticated
            and request.user.is_staff
        )

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        return (
            request.user.is_authenticated
            and request.user.is_staff
        )