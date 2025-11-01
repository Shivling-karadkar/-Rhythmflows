from rest_framework.serializers import ModelSerializer
from .models import StudentModel
from rest_framework import serializers
class Student_Serializer(serializers.ModelSerializer):
    class Meta:
        model=StudentModel
        fields='__all__'
    
    