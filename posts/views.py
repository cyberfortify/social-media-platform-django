from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from friends.models import Follow
from django.db.models import Q
from django.contrib.auth.models import User
from .models import Post
from .forms import PostForm, CommentForm
from notifications.models import Notification
from notifications.utils import send_realtime_notification


@login_required
def feed(request):
    posts = Post.objects.filter(
    Q(author__profile__is_private=False) |
    Q(
        author__profile__is_private=True,
        author__in=User.objects.filter(
            following__follower=request.user,
            followers__following=request.user,
        )
    )
).select_related("author", "author__profile").prefetch_related("comments", "likes")

    if request.method == "POST":
        # This POST is for creating a new post
        post_form = PostForm(request.POST, request.FILES)
        if post_form.is_valid():
            new_post = post_form.save(commit=False)
            new_post.author = request.user
            new_post.save()
            messages.success(request, "Your post has been shared.")
            return redirect("home")
    else:
        post_form = PostForm()

    context = {
        "posts": posts,
        "post_form": post_form,
        "comment_form": CommentForm(),
    }
    return render(request, "posts/feed.html", context)


@login_required
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.select_related("author")

    if request.method == "POST":
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()

            # Notification for comment
            if post.author != request.user:
                Notification.objects.create(
                    user=post.author,
                    actor=request.user,
                    notification_type="comment",
                    post=post,
                )
                send_realtime_notification(
                    post.author.id,
                    f"{request.user.username} comment your post"
                )

            messages.success(request, "Comment added.")
            return redirect("post_detail", pk=post.pk)
    else:
        comment_form = CommentForm()

    context = {
        "post": post,
        "comments": comments,
        "comment_form": comment_form,
    }
    return render(request, "posts/post_detail.html", context)


@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()

            # Notification for comment (inline form)
            if post.author != request.user:
                Notification.objects.create(
                    user=post.author,
                    actor=request.user,
                    notification_type="comment",
                    post=post,
                )
                send_realtime_notification(
                    post.author.id,
                    f"{request.user.username} comment your post"
                )

    return redirect("home")


@login_required
def toggle_like(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

        # Notification for like
        if post.author != request.user:
            Notification.objects.create(
            user=post.author,
            actor=request.user,
            notification_type="like",
            post=post,
        )

        send_realtime_notification(
            post.author.id,
            f"{request.user.username} liked your post"
        )

    return redirect("home")
