from django.urls import path
from . import views

urlpatterns = [
    path('upload/',views.upload_file,name='upload_file'),
    path('profile/',views.profile_view,name='profile_view'),
]
