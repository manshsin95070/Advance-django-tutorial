from django.urls import path
from . import views

urlpatterns = [
    path('',views.show_massages,name='show_massages')
]
