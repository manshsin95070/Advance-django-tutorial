from django.shortcuts import render,redirect
from .models import Post
from django.db.models import Q

# Create your views here.
def shearch_list(request):
    query=request.GET.get('q')
    category=request.GET.get('category')

    posts=Post.objects.all()

    if query:
        posts=posts.filter(
            Q(title__icontains=query)|
            Q(content__icontains=query)
        )

    if category:
        posts=posts.filter(category__iexact=category)

    return render(request,'shearch.html',
        {"query":query,
         'posts':posts,
         'category':category})