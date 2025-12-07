from rest_framework import serializers
from .models import Poll
from users.serializers import UserSerializer

class PollSerializer(serializers.ModelSerializer):
    created_by = UserSerializer(read_only=True)
    
    class Meta:
        model = Poll
        fields = ['id', 'title', 'description', 'created_by', 'created_at', 
                  'updated_at', 'expires_at', 'is_active', 'allow_anonymous']
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']
