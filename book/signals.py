from django.core.mail import send_mail
from django.db.models.signals import pre_delete
from django.dispatch import receiver

from account.models import CustomUser
from book.models import Book


@receiver(pre_delete, sender=Book)
def pre_delete(sender, instance, **kwargs):
    if instance:
        user=instance.user
        user=CustomUser.objects.filter(username=user).first()
        if user:
            send_mail(

                subject="Sizni kitobingiz ochirildi",

                message="Sizga saytimizda salom",

                from_email="aliyer.temur95@gmail.com",

                recipient_list=[user.email],

                fail_silently=False,

            )
            # print('nima gap')

