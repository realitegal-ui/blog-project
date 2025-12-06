from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)
from .models import Post 
from .forms import PostCreationForm, PostChangeForm
from django.urls import reverse_lazy


class PostListview(ListView):
    model = Post
    template_name = 'posts/home.html'
    context_object_name = 'posts'

class PostDetailview(DetailView):
    model = Post
    template_name = 'posts/detail.html'

class PostCreateView(CreateView):
    model = Post
    form_class = PostCreationForm
    template_name = 'posts/create.html'
    success_url = reverse_lazy('home')

class PostupdateView(UpdateView):
    model = Post
    form_class = PostChangeForm
    template_name = 'posts/update.html'
    success_url = reverse_lazy('home')

class PostDeleteView(DeleteView):
    model = Post
    template_name = 'posts/delete.html'
    success_url = reverse_lazy('home')