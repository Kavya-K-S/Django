from django.contrib import admin
from django.urls import path
from boards import views
urlpatterns = [
    path('',views.home,name='hello'),
    path('admin/', admin.site.urls),
]
