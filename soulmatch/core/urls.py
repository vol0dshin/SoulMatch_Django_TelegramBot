from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home'),
    path('login/', views.login_page, name='login'),
    path('register/', views.register_page, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),


    # API
    path('api/auth/register', views.register_view),
    path('api/auth/login', views.login_view),
    path('api/profiles', views.profiles_view),
    path('api/swipe', views.swipe_view),
    path('api/liked', views.liked_users_view),

]
