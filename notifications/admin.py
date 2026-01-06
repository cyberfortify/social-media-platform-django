from django.contrib import admin
from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("user", "actor", "notification_type", "post", "is_read", "created_at")
    list_filter = ("notification_type", "is_read")
    search_fields = ("user__username", "actor__username")
