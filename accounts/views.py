from django.shortcuts import get_object_or_404, redirect, render
from .forms import SignUpForm
from django.contrib.auth import authenticate, login
from .models import Profile
# Create your views here.

def signup (request) : 
    
    if request.method == "POST" : 
        form = SignUpForm(request.POST)
        if form.is_valid() : 
            user = form.save()
            # username = form.cleaned_data['username']
            # password1 = form.cleaned_data['password1']
            # user = authenticate(username=username, password1=password1)
            login(request, user)
            return redirect('/accounts/profile')
    else : 
        form = SignUpForm()

    context = {
       'form' : form
   }
    return render(request, 'registration/signup.html', context)

def profile (request): 
    profile = get_object_or_404(Profile, user=request.user)
    return render (request, 'accountsFront/profile.html', {'profile' : profile})

def edit_profile (request) : 
    return render(request, "accountsFront/edit_profile.html", {})