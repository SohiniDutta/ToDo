from rest_framework import serializers
from todoapp.models import task

class taskSerializer(serializers.ModelSerializer):
    class Meta():
        model  = task
        fields = '__all__'