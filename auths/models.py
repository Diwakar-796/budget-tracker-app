from django.db import models
from django.contrib.auth.models import AbstractUser
from shortuuid.django_fields import ShortUUIDField
from django.utils.safestring import mark_safe

# Create your models here.

class User(AbstractUser):
    uid = ShortUUIDField(unique=True, length=10, max_length=20, prefix='u', alphabet='1234567890')
    username = models.CharField(unique=True, max_length=50)
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    image = models.ImageField(default='profile_pics/default.png', upload_to='profile_pics/')
    address = models.CharField(null=True, blank=True)
    country = models.CharField(null=True, blank=True)
    phone = models.CharField(null=True, blank=True)
    bio = models.TextField(null=True, blank=True)

    class Meta:
        verbose_name_plural = 'Users'

    def save(self, *args, **kwargs):
        if self.email and not self.username:
            self.username = self.email.split('@')[0]
        super().save(*args, **kwargs)

    def img(self):
        return mark_safe(f'<img src="{self.image.url}" width="50" height="50" />')

    def __str__(self):
        return self.username or self.email or "Anonymous"
