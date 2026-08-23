from django.urls import path
from . import views

urlpatterns = [
    path('',views.profile_upload,name='profile_upload'),
    path('view/',views.profile_view,name='profile_view'),
]
