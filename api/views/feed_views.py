from rest_framework.generics import ListAPIView
from rest_framework.permissions import IsAuthenticated
from posts.models import Post
from api.serializers.post_serializer import PostSerializer


class FeedAPIView(ListAPIView):
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        # Show public posts OR posts from friends
        return Post.objects.select_related(
            "author"
        ).prefetch_related(
            "likes",
            "comments"
        ).order_by("-created_at")
