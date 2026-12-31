from rest_framework import serializers
from .models import Community

class CommunitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Community
        fields = ["id", "name", "description", "creator", "created_at"]
        read_only_fields = ["id", "creator", "created_at"]