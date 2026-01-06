from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm
from friends.models import FriendRequest, Follow
from posts.models import Post
from django.db.models import Q


def home(request):
    # ab home posts app handle kar raha hai, par agar koi direct call kare to redirect kar sakte ho
    return redirect("home")


def register(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Your account has been created. You can now log in.")
            return redirect("login")
    else:
        form = UserRegisterForm()
    return render(request, "users/register.html", {"form": form})


@login_required
def profile(request, username=None):
    if username:
        user_obj = get_object_or_404(User, username=username)
    else:
        user_obj = request.user

    is_own_profile = (request.user == user_obj)

    # Check friendship (mutual follow)
    is_friend = False
    if request.user.is_authenticated and request.user != user_obj:
        following = Follow.objects.filter(follower=request.user, following=user_obj).exists()
        follower = Follow.objects.filter(follower=user_obj, following=request.user).exists()
        is_friend = following and follower


    is_following = False
    has_sent_request = False
    has_received_request = False

    if request.user.is_authenticated and not is_own_profile:
        is_following = Follow.objects.filter(follower=request.user, following=user_obj).exists()
        has_sent_request = FriendRequest.objects.filter(
            from_user=request.user, to_user=user_obj, is_accepted=False
        ).exists()
        has_received_request = FriendRequest.objects.filter(
            from_user=user_obj, to_user=request.user, is_accepted=False
        ).exists()

    if request.method == "POST" and is_own_profile:
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect("profile", username=request.user.username)
    else:
        if is_own_profile:
            u_form = UserUpdateForm(instance=request.user)
            p_form = ProfileUpdateForm(instance=request.user.profile)
        else:
            u_form = None
            p_form = None

    if user_obj.profile.is_private and not is_own_profile and not is_friend:
        has_sent_request = FriendRequest.objects.filter(
            from_user=request.user,
            to_user=user_obj,
            is_accepted=False
        ).exists()

        has_received_request = FriendRequest.objects.filter(
            from_user=user_obj,
            to_user=request.user,
            is_accepted=False
        ).exists()

        return render(
            request,
            "users/private_profile.html",
            {
                "user_obj": user_obj,
                "has_sent_request": has_sent_request,
                "has_received_request": has_received_request,
            }
        )



    context = {
        "user_obj": user_obj,
        "u_form": u_form,
        "p_form": p_form,
        "is_own_profile": is_own_profile,
        "is_following": is_following,
        "has_sent_request": has_sent_request,
        "has_received_request": has_received_request,
    }
    return render(request, "users/profile.html", context)


@login_required
def search(request):
    query = request.GET.get("q", "").strip()

    users = []
    posts = []

    if query:
        users = User.objects.filter(
            Q(username__icontains=query) |
            Q(email__icontains=query)
        )

        posts = Post.objects.filter(
            Q(content__icontains=query)
        ).select_related("author")

    context = {
        "query": query,
        "users": users,
        "posts": posts,
    }
    return render(request, "search/results.html", context)