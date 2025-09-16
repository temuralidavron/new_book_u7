from django.core.exceptions import PermissionDenied

from account.models import Role
from config.settings import EMAIL_HOST_USER


# def requered_user(request,*args,**kwargs):
#     def wrapper(func):
#         result=func(*args,**kwargs)

def user_requeired(func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            raise PermissionDenied("Siz mumkin emas")
        return func(request, *args, **kwargs)

    return wrapper


def is_admin(func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.role == Role.ADMIN:
            return func(request, *args, **kwargs)
        raise PermissionDenied("Siz mumkin emas")

    return wrapper


def is_editor(func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated and not request.user.role == Role.EDITOR:
            raise PermissionDenied("Siz mumkin emas")
        return func(request, *args, **kwargs)

    return wrapper


def is_reader(func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated and not request.user.role == Role.READER:
            raise PermissionDenied("Siz mumkin emas")
        return func(request, *args, **kwargs)

    return wrapper


# send email
from django.core.mail import send_mail


def send_simple_email():
    send_mail(

        subject="Django projectdan u7 ga ",

        message="Sizga saytimizda salom",

        from_email="aliyer.temur95@gmail.com",

        recipient_list=["murod8013@gmail.com", 'jasurqaxxarov5@gmail.com'],

        fail_silently=False,

    )


from django.core.mail import EmailMultiAlternatives


def send_html_email(to_email,code,username):
    subject = "Parollni o'zgartirish"

    from_email = EMAIL_HOST_USER

    to = [to_email]

    text_content = f"Parolingizni tiklash uchun quyidagi linkni bosing:"

    html_content = f"""
        <html>
        <body>
        <p> { code } </p>
            <h2>Salom, {username}!</h2>
            <p>Parolingizni tiklash uchun quyidagi tugmaga bosing:</p>
            <p style="text-align:center;">
                <a href="#" 
                   style="display:inline-block;padding:10px 20px;
                          background:#2563eb;color:#fff;
                          text-decoration:none;border-radius:5px;">
                    Parolni tiklash
                </a>
            </p>
            <p>Agar tugma ishlamasa, linkni brauzerga ko‘chirib o‘tkazing:</p>
            <p><a href="http://127.0.0.1:8000/account/done/?name={username}">Submit</a></p>
        </body>
        </html>
        """

    email = EmailMultiAlternatives(subject, text_content,from_email, to)

    email.attach_alternative(html_content, "text/html")

    email.send()
