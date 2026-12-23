from django.contrib import admin
from django.urls import path,include
from web.views import index,signup,signin,signout,secure,contact_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',index, name='home'),
    path('signup',signup, name='signup'),
    path('signin',signin, name='signin'),
    path('signout',signout, name='signout'),
    path('secure',secure,name='secure'),
    path("contact", contact_view, name="contact"),
    path("anymail/", include("anymail.urls")),
]   

# Serve Static and Media files
from django.conf import settings
from django.conf.urls.static import static
if settings.DEBUG:   
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 
    urlpatterns+=static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

