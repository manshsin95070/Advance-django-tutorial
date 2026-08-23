from django.shortcuts import render,redirect
from .forms import Profile_file
from .models import Profile
from django.contrib import messages

# Create your views here.
def profile_upload(request):
    if request.method=='POST':
        form=Profile_file(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,'This file is successfully uploaded')
            return redirect('profile_view')
        else:
            messages.error(request,'The file Uploaded Failed')
    else:
        form=Profile_file()
        return render(request,'profile_upload.html',{'form':form})

def profile_view(request):
    profile=Profile.objects.all()
    return render(request,'profile_view.html',{'profile':profile})