from django.contrib import admin
from django.urls import path
from web.views import index,signup,signin,signout,secure

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',index, name='home'),
    path('signup',signup, name='signup'),
    path('signin',signin, name='signin'),
    path('signout',signout, name='signout'),
    path('secure',secure,name='secure')
]   

# Serve Static and Media files
from django.conf import settings
from django.conf.urls.static import static
if settings.DEBUG:   
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 
    urlpatterns+=static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

