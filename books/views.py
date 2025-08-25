from django.views.generic import ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Book


class BookListView(ListView):
    model = Book
    template_name = "books/book_list.html"
    context_object_name = "books"


class BookCreateView(LoginRequiredMixin, CreateView):
    model = Book
    fields = ["title", "author"]
    template_name = "books/book_from.html"
    success_url = reverse_lazy("book-list")
    login_url = "/admin/login"


