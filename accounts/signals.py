from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User  # add this
from .models import Profile  # ✅ ito ang kulang mo


@receiver(post_save, sender=User)
def create_profile_for_user(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
