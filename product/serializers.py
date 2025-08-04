from rest_framework import serializers
from .models import TrainingCenter

class TrainingCenterSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrainingCenter
        fields = '__all__'
