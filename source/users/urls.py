from django.urls import path
from users.views import login_view, logout_view

app_name = "users"

urlpatterns = [
    path('accounts/login/', login_view, name='login'),
    path('accounts/logout/', logout_view, name='logout')
]