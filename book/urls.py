from django.urls import path

from .views import get_book, create_book, detail_book, update_book, delete_book, AuthorView, AuthorDetailView, \
    AuthorCreateView, AuthorUpdateView, AuthorDeleteView

app_name = 'book'
urlpatterns=[
    path('',get_book,name='list-book'),
    path('create/',create_book,name='create-book'),
    path('detail/<int:pk>/',detail_book,name='detail-book'),
    path('update/<int:pk>/',update_book,name='update-book'),
    path('delete/<int:pk>/',delete_book,name='delete-book'),

    # author crud
    path('author-list/',AuthorView.as_view(),name='author-list'),
    path('author-detail/<int:pk>/',AuthorDetailView.as_view(),name='author-detail'),
    path('author-update/<int:pk>/',AuthorUpdateView.as_view(),name='author-update'),
    path('author-delete/<int:pk>/',AuthorDeleteView.as_view(),name='author-delete'),
    path('author-create/',AuthorCreateView.as_view(),name='author-create'),

]