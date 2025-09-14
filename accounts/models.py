from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    class Gender(models.TextChoices):
        MALE = "M", _("Male")
        FEMALE = "F", _("Female")

    class Role(models.TextChoices):
        SUPERUSER = "superuser", _("Superuser")
        ADMIN = "admin", _("Admin")
        USER = "user", _("User")

    full_name = models.CharField(max_length=256)
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=1, choices=Gender.choices, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.USER)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["full_name"]

    def __str__(self):
        return self.email
