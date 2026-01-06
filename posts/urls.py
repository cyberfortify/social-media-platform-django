from django.urls import path
from . import views

urlpatterns = [
    path("", views.feed, name="home"),  # feed as home
    path("post/<int:pk>/", views.post_detail, name="post_detail"),
    path("post/<int:pk>/comment/", views.add_comment, name="add_comment"),
    path("post/<int:pk>/like/", views.toggle_like, name="toggle_like"),
]
