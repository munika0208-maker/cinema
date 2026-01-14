from django.shortcuts import render, redirect
from django.urls import is_valid_path

from .forms import ArticleForm, LoginForm, RegisterForm
from .models import *
from django.contrib.auth import login, logout
from django.contrib import messages
from django.db.models import Q


def index(request):
    categories = Category.objects.all()
    articles = Article.objects.all()

    sort_field = request.GET.get('sort')
    if sort_field:
        articles = articles.order_by(sort_field)

    context = {
        'title': 'Home',
        'categories': categories,
        'articles': articles,

    }
    return render(request, 'blog/index.html', context)


def category_page(request, category_id):
    category = Category.objects.get(pk=category_id)
    categories = Category.objects.all()
    articles = Article.objects.filter(category_id=category_id)

    context = {
        'title': f"{category.title}",
        'category': category,
        'articles': articles,
        'categories': categories,

    }

    return render(request, 'blog/index.html', context)


def article_detail(request, article_id):
    article = Article.objects.get(pk=article_id)
    article.views += 1000
    article.save()
    articles = Article.objects.all()
    articles = articles.order_by('-views')

    context = {
        'title': f"{article.title}",
        'article': article,
        'articles': articles,
    }

    return render(request, 'blog/article_detail.html', context)


def add_article(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = Article.objects.create(**form.cleaned_data)
            article.save()
            return redirect('article', article.pk)
    else:
        form = ArticleForm()

    context = {
        'form': form,
        'title': 'Add Article',
    }

    return render(request, 'blog/add_article.html', context)


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = LoginForm()

    context = {
        'login_form': form,
        'title': 'Login',
    }
    return render(request, 'blog/user_login.html', context)


def logout_user(request):
    logout(request)
    return redirect('user_login')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')

    else:
        form = RegisterForm()

    context = {
        'register_form': form,
        'title': 'Register',
    }

    return render(request, 'blog/register.html', context)


def search_results(request):
    word = request.GET.get('q')
    articles = Article.objects.filter(
        Q(title__icontains=word) | Q(text__icontains=word)
    )

    context = {

        'articles': articles,
        'word': word,
        'title': 'Search Results',
    }

    return render(request, 'blog/index.html', context)


def update_article(request, id=id):
    instance = Article.objects.get(id=id)
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            form.save()
            return redirect('article', id)

        else:

            return redirect('update', id)
    else:
        form = ArticleForm(instance=instance)

    context = {
        'form': form,
        'title': 'Update Article'
    }


    return render(request, 'blog/add_article.html', context)


def article_delete(request, id):
    article = Article.objects.get(pk=id)
    if request.method == 'POST':
        article.delete()
        return redirect('index')

    context = {
        'title': 'Delete Article',
        'article': article,
    }

    return render(request, 'blog/article_delete.html', context)
