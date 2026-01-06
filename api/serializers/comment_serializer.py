from rest_framework import serializers
from posts.models import Comment
from .user_serializer import UserSerializer


class CommentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = [
            "id",
            "user",
            "post",
            "text",
            "created_at",
        ]
        read_only_fields = ["user"]
