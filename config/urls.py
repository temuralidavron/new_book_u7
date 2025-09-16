from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from transaction.views import create_transaction

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('book.urls',namespace='book')),
    path('account/',include('account.urls',namespace='account')),
    path('transaction/',create_transaction,name='transaction'),
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
