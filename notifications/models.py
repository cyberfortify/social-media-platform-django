from django.db import models
from django.contrib.auth.models import User


NOTIFICATION_TYPES = (
    ("like", "Like"),
    ("comment", "Comment"),
    ("friend_request", "Friend Request"),
    ("follow", "Follow"),
)


class Notification(models.Model):
    user = models.ForeignKey(
        User, related_name="notifications", on_delete=models.CASCADE
    )  # receiver
    actor = models.ForeignKey(
        User, related_name="actions", on_delete=models.CASCADE
    )  # who did it
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    post = models.ForeignKey(
        "posts.Post", null=True, blank=True, on_delete=models.CASCADE
    )
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.actor} -> {self.user} [{self.notification_type}]"
