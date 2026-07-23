from rest_framework.permissions import BasePermission


class IsAuthenticatedFormationMember(BasePermission):
    """Require authentication and an active django-formation membership."""

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.adhesions_formation.filter(actif=True).exists()

    def has_object_permission(self, request, view, obj):
        etablissement_id = getattr(obj, "etablissement_id", None)
        if etablissement_id is None and hasattr(obj, "moniteur"):
            etablissement_id = obj.moniteur.etablissement_id
        if etablissement_id is None and hasattr(obj, "vehicule"):
            etablissement_id = obj.vehicule.etablissement_id
        return request.user.adhesions_formation.filter(
            actif=True,
            etablissement_id=etablissement_id,
        ).exists()
