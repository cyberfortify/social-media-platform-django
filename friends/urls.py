from django.urls import path
from . import views

urlpatterns = [
    path("requests/", views.friend_requests_list, name="friend_requests"),
    path("requests/<int:request_id>/<str:action>/", views.respond_friend_request, name="respond_friend_request"),
    path("add/<str:username>/", views.send_friend_request, name="send_friend_request"),
    path("follow/<str:username>/", views.toggle_follow, name="toggle_follow_user"),
    path("list/<str:username>/", views.friends_list, name="friends_list"),
]
