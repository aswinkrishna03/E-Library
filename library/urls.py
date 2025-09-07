from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('login/', views.user_login, name='login'),
    path('home/', views.home, name='home'),
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),  # Logout
]
