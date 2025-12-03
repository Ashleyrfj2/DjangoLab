from django.shortcuts import render

from rest_framework import generics
from .serializers import ContactSerializer
from .models import Company

class ContactList(generics.ListCreateAPIView):
    queryset = Company.objects.all().order_by('id') # tell django how to retrieve all objects from the DB, order by id ascending
    serializer_class = ContactSerializer # tell django what serializer to use

class ContactDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Company.objects.all().order_by('id')
    serializer_class = ContactSerializer
