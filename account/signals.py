from django.core.mail import send_mail
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from account.models import CustomUser, Profile, Role

@receiver(pre_save, sender=CustomUser)
def create_custom_user_role(sender, instance, **kwargs):
    if instance:
        instance.role=Role.MEMBER


@receiver(post_save, sender=CustomUser)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
        send_mail(

            subject="Biz saytimizga xush kelibsiz  ",

            message="Sizga saytimizda salom",

            from_email="aliyer.temur95@gmail.com",

            recipient_list=[instance.email],

            fail_silently=False,

        )


