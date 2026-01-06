from rest_framework import serializers
from users.models import UserProfile
from .user_serializer import UserSerializer


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = UserProfile
        fields = [
            "id",
            "user",
            "bio",
            "profile_picture",
            "cover_photo",
            "location",
            "website",
            "is_private",
        ]
