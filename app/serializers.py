from rest_framework import serializers
from app.models import *

class StaffMS(serializers.ModelSerializer):
    class Meta:
        model=Staff
        fields='__all__'

