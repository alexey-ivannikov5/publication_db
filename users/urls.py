from django.urls import path, include
from . import views

app_name = 'users'

urlpatterns = [
    path('registration/', views.RegisterView.as_view(), name='registration'),

    path('profile/edit/', views.ProfileEditView.as_view(), name='profile_edit'),
    path('', include('django.contrib.auth.urls')),

    path('profile/<str:username>/', views.UserProfileView.as_view(), name='profile_detail'),
]