# Django
from django.db import models


class FcToolPermissions(models.Model):
    """
    Dummy model for permissions.
    """

    class Meta:
        managed = False
        default_permissions = ()
        permissions = (("basic_access", "Can access FC Tools"),)
