from django.urls import path
from . import views

urlpatterns = [
    path('api/Company', views.ContactList.as_view(), name='contact_list'),
    path('api/Company/<int:pk>', views.ContactDetail.as_view(), name='contact_detail'), # api/contacts will be routed to the ContactDetail view for handling
]