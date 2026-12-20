from django.shortcuts import render,redirect
from django.contrib import auth, messages; from django.contrib.auth.models import User
def index (request):
    return render (request, 'index.html')
def signup(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        if User.objects.filter(username=username).exists():
            messages.info(request,'User already SignedUp')
        else:
            User.objects.create_user(username=username, password=password)
            messages.info(request,'User SignedUp Successfully')
            return redirect('signin')    
    return render(request, 'signup.html')
def signin(request):
  if request.method=='POST':
          username=request.POST.get('username')
          password=request.POST.get('password')
          user=auth.authenticate(username=username,password=password)
          if user !=None:
              auth.login(request,user)
              messages.info(request,'User Logged In')
              return redirect('secure')
          else:
              messages.info(request,'Credential Mismatch')
  return render(request, 'signin.html')
def secure(request):
    return render (request,'secure.html')
def signout(request):
    auth.logout(request)
    messages.info(request,'User Logged out')
    return redirect('home')





