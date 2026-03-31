
from django.urls import path
from .views import *

urlpatterns = [
    path('register/', register_page, name='register'),
    path('login/', login_page, name='login'),
    path('logout/', logout_page, name='logout'),
    path('dashboard/', dashboard, name='dashboard'),
    path('profile/', profile_view, name='profile_view'),
    path('profile_update/', profile_update, name='profile_update'),
    path('add_calorie/', add_calorie, name='add_calorie'),
]
