from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from apps.core.views import HomeView

urlpatterns = [
    path('', HomeView.as_view(), name='home'), 
    path('', include('apps.users.urls')),
    path('admin/', admin.site.urls),
    path('tasks/', include('apps.tasks.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]