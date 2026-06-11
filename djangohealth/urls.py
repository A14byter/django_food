
from django.contrib import admin
from django.urls import path
from app.views import SignUpView,LogInView,FoodView,BoxView,LogOutView
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/',SignUpView, name='signup'),
    path('login/',LogInView, name='login'),
    path('',FoodView, name='food'),
    path('box/',BoxView,name='box'),
    path('logout/',LogInView , name='logout')
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
