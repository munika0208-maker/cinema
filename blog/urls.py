from tkinter.font import names

from django.urls import path
from .views import *


urlpatterns = [
    path('',index,name='index'),
    path('category/<int:category_id>', category_page, name='category'),
    path('article/<int:article_id>', article_detail, name='article'),
    path('add_article/', add_article, name='add_article'),
    path('user_login/', user_login, name='user_login'),
    path('logout/',logout_user,name='user_logout'),
    path('register/',register, name='register'),
    path('search/', search_results, name='search'),
    path('article_delete/<int:id>/', article_delete, name='article_delete'),
    path('update/<int:id>/',update_article, name='update')
]
