from django.shortcuts import render
from django.contrib import messages
# Create your views here.
def show_massages(request):
    messages.debug(request,'this is a massage of debug')
    messages.info(request,'this is a info massage')
    messages.success(request,'hey this is a success massage')
    messages.error(request,'this is error massage')
    return render(request,'massage.html')