# from django.contrib.auth.decorators import permission_required, login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from book.forms import BookForm, AuthorForm
from book.models import Book, Author


def get_book(request):
    q = request.GET.get('q')
    books = Book.objects.all()

    if q:
        books = books.filter(Q(title__icontains=q) | Q(description__icontains=q))

    paginator = Paginator(books, 2)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)

    context = {
        'books': page_obj,  # MUHIM: sahifalangan obyektni uzatamiz
        'page_obj': page_obj,
    }
    return render(request, 'book/list.html', context)


# @is_admin
# @login_required
# @permission_required("book.add_book", raise_exception=True)
def create_book(request):
    if request.method == "POST":
        form=BookForm(request.POST,request.FILES)
        if form.is_valid():
           book=form.save(commit=False)
           book.user=request.user
           book.save()
           return redirect("book:list-book")

    else:
        form=BookForm()
    return render(request,"book/create.html",{"form":form})

# @user_requeired
def detail_book(request,pk):
    book=Book.objects.get(pk=pk)
    context={
        "book":book
    }
    return render(request,"book/detail.html",context)

# @login_required
# @permission_required("book.change_book", raise_exception=True)
def update_book(request,pk):
    book=Book.objects.get(pk=pk)
    if request.method == "POST":
        form=BookForm(request.POST,instance=book)
        if form.is_valid():
            form.save()
            return redirect("book:list-book")
    else:
        form=BookForm(instance=book)

    return render(request,"book/create.html",{"form":form})
#
# @login_required
# @permission_required("book.delete_book", raise_exception=True)
def delete_book(request,pk):
    book=Book.objects.get(pk=pk)
    if request.method == "POST":
        book.delete()
        return redirect("book:list-book")
    return render(request,"book/delete.html",{"book":book})



# author crud class based


class AuthorView(ListView):
    model=Author
    template_name="author/list.html"
    context_object_name="authors"


class AuthorDetailView(DetailView):
    model=Author
    template_name="author/detail.html"
    context_object_name="author"
    pk_url_kwarg="pk"

class AuthorCreateView(CreateView):
    form_class=AuthorForm
    template_name="author/create.html"
    context_object_name="form"
    success_url = reverse_lazy("book:author-list")


class AuthorUpdateView(UpdateView):
    model = Author
    form_class=AuthorForm
    template_name="author/create.html"
    context_object_name="form"
    pk_url_kwarg="pk"
    success_url = reverse_lazy("book:author-list")


class AuthorDeleteView(DeleteView):
    model = Author
    template_name="author/delete.html"
    context_object_name="author"
    pk_url_kwarg="pk"
    success_url = reverse_lazy("book:author-list")