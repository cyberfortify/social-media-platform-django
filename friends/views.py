from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User

from .models import FriendRequest, Follow
from notifications.models import Notification


@login_required
def send_friend_request(request, username):
    to_user = get_object_or_404(User, username=username)

    if to_user == request.user:
        messages.warning(request, "You cannot send a friend request to yourself.")
        return redirect("profile", username=username)

    friend_request, created = FriendRequest.objects.get_or_create(
        from_user=request.user,
        to_user=to_user,
    )

    if created:
        # Notification for friend request
        Notification.objects.create(
            user=to_user,
            actor=request.user,
            notification_type="friend_request",
        )
        messages.success(request, "Friend request sent.")
    else:
        messages.info(request, "Friend request already sent.")

    return redirect("profile", username=username)


@login_required
def friend_requests_list(request):
    requests = request.user.received_friend_requests.filter(is_accepted=False)
    return render(request, "friends/friend_requests.html", {"requests": requests})


@login_required
def respond_friend_request(request, request_id, action):
    friend_request = get_object_or_404(FriendRequest, id=request_id, to_user=request.user)

    if action == "accept":
        friend_request.is_accepted = True
        friend_request.save()

        Follow.objects.get_or_create(
            follower=request.user,
            following=friend_request.from_user
        )
        Follow.objects.get_or_create(
            follower=friend_request.from_user,
            following=request.user
        )

        messages.success(request, "Friend request accepted.")
    elif action == "reject":
        friend_request.delete()
        messages.info(request, "Friend request rejected.")

    return redirect("friend_requests")


@login_required
def toggle_follow(request, username):
    target_user = get_object_or_404(User, username=username)

    if target_user.profile.is_private:
        messages.warning(
            request,
            "This account is private. Send a friend request instead."
        )
        return redirect("profile", username=username)

    if target_user == request.user:
        messages.warning(request, "You cannot follow yourself.")
        return redirect("profile", username=username)

    follow_qs = Follow.objects.filter(follower=request.user, following=target_user)

    if follow_qs.exists():
        follow_qs.delete()
        messages.info(request, f"You unfollowed {target_user.username}.")
    else:
        Follow.objects.create(follower=request.user, following=target_user)
        # Notification for follow
        Notification.objects.create(
            user=target_user,
            actor=request.user,
            notification_type="follow",
        )
        messages.success(request, f"You are now following {target_user.username}.")

    return redirect("profile", username=username)


@login_required
def friends_list(request, username=None):
    user_obj = get_object_or_404(User, username=username) if username else request.user

    # Simple definition of friends: mutual follows
    following = set(Follow.objects.filter(follower=user_obj).values_list("following_id", flat=True))
    followers = set(Follow.objects.filter(following=user_obj).values_list("follower_id", flat=True))
    mutual_ids = following.intersection(followers)
    friends = User.objects.filter(id__in=mutual_ids)

    context = {
        "user_obj": user_obj,
        "friends": friends,
    }
    return render(request, "friends/friends_list.html", context)
