from rest_framework import serializers
from .models import *


class ChatSerializer(serializers.ModelSerializer):
    title = serializers.CharField(
        max_length=200,
        min_length=1,
        trim_whitespace=True
    )
    class Meta:
        model = Chat
        fields = '__all__'
        read_only_fields = ['id', 'created_at']


class MessageSerializer(serializers.ModelSerializer):
    text = serializers.CharField(
        max_length=5000,
        min_length=1,
        trim_whitespace=True
    )
    
    class Meta:
        model = Message
        fields = '__all__'
        read_only_fields = ['id', 'created_at']