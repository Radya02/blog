from rest_framework import serializers
from .models import Like


class LikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Like
        fields = ['id', 'account', 'post', 'created_at']
        read_only_fields = ['account', 'created_at']


class LikeToggleSerializer(serializers.Serializer):
    post = serializers.PrimaryKeyRelatedField(queryset=__import__('posts.models', fromlist=['Post']).Post.objects.all())