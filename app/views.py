from django.shortcuts import render
from app.serializers import *
# Create your views here.
from rest_framework.viewsets import ModelViewSet
class StaffByMV(ModelViewSet):
    serializer_class=StaffMS
    queryset=Staff.objects.all()