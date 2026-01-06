from django.urls import path
from api.views.feed_views import FeedAPIView
from api.views.post_views import CreatePostAPIView
from api.views.like_views import ToggleLikeAPIView
from api.views.comment_views import CreateCommentAPIView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = [
    path("feed/", FeedAPIView.as_view(), name="api-feed"),
    path("posts/create/", CreatePostAPIView.as_view(), name="api-create-post"),
    path("posts/<int:post_id>/like/", ToggleLikeAPIView.as_view(), name="api-like"),
    path("posts/<int:post_id>/comment/", CreateCommentAPIView.as_view(), name="api-comment"),
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
