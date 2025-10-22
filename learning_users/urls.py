from django.contrib import admin
from django.urls import path, include
from basic_app import views

urlpatterns = [
    path('', views.index, name='index'),          # Root URL → index page
    path('admin/', admin.site.urls),
    path('basic_app/', include('basic_app.urls')), # Include app URLs
    path('logout/',views.user_logout,name='logout'),
    path('special/',views.special,name='special'),
   
]
