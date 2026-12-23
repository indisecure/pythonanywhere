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

# Contact Form

from django.conf import settings
from django.core.mail import EmailMessage
from .forms import ContactForm


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            recipient = settings.ADMIN_NOTIFY_EMAIL or settings.DEFAULT_FROM_EMAIL

            email = EmailMessage(
                subject=f"[Contact] {data['subject']}",
                body=(
                    f"Name: {data['name']}\n"
                    f"Email: {data['email']}\n\n"
                    f"{data['message']}"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[recipient],
                reply_to=[data["email"]],
            )

            try:
                email.send(fail_silently=False)
            except Exception:
                messages.error(
                    request,
                    "We couldn't send your message right now. Please try again shortly.",
                )
            else:
                messages.success(request, "Thanks—your message has been sent.")
                return redirect("contact")
    else:
        form = ContactForm()

    return render(request, "contact.html", {"form": form})