from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

class UserManager(BaseUserManager):
    def create_user(self, phone, first_name, last_name, city, password=None):
        if not phone:
            raise ValueError("Phone number is required")
        user = self.model(
            phone=phone,
            first_name=first_name,
            last_name=last_name,
            city=city
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone, first_name, last_name, city, password=None):
        user = self.create_user(phone, first_name, last_name, city, password)
        user.is_admin = False
        user.save(using=self._db)
        return user

class User(AbstractBaseUser):
    phone = models.CharField(max_length=15, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    city = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)   # ✅ required for admin
    is_superuser = models.BooleanField(default=False)  # ✅ required for admin

    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = ['first_name', 'last_name', 'city']

    objects = UserManager()

    def __str__(self):
        return self.phone + ", " + self.first_name + " " + self.last_name

    # ✅ Required for Django admin
    def has_perm(self, perm, obj=None):
        return self.is_superuser

    def has_module_perms(self, app_label):
        return self.is_superuser