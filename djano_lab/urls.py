
from django.contrib import admin
from django.urls import path
from django.contrib import admin
from django.urls import path
from django.conf.urls import include # add this

urlpatterns = [
    path('', include('companies.urls')), # add this
    path('admin/', admin.site.urls),
]
