from django.shortcuts import render,redirect
from .forms import Profileform
from .models import Profile
from django.contrib import messages

# Create your views here.
def upload_file(request):
    if request.method=='POST':
        form=Profileform(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,"profile uploaded success")
            return redirect('profile_view')
        else:
            messages.error(request,"profile uploaded failed")
    else:
        form=Profileform()
        return render(request,'profile_upload.html',{'form':form})

def profile_view(request):
    profile=Profile.objects.all()
    return render(request,'profile_view.html',{'profile':profile})
                