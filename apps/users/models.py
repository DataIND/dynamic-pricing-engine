from django.db import models

# Create your models here.


from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    tenant_id = models.UUIDField(null=True, blank=True)

    role = models.CharField(
        max_length=20,
        choices=[
            ("admin", "Admin"),
            ("manager", "Manager"),
            ("viewer", "Viewer"),
        ],
        default="viewer"
    )