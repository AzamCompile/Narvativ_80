from django.urls import path
from .views import profile, manager_panel
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('profile/', profile, name='profile'),
    path('manager-panel/', manager_panel, name='manager_panel'),
]