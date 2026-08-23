from django.urls import path
from . import views

urlpatterns = [
    path('',views.shearch_list,name='shearch_list'),
]
