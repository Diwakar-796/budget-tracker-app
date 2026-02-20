from django.db.models.signals import post_save
from django.dispatch import receiver
from auths.models import User
from core.models import Account

@receiver(post_save, sender=User)
def create_default_account(sender, instance, created, **kwargs):
    if created:
        Account.objects.create(
            user=instance,
            title="Cash",
            opening_balance=0
        )