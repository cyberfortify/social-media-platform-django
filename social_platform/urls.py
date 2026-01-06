from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    # Feed (home)
    path("", include("posts.urls")),

    # Users routes
    path("users/", include("users.urls")),

    # Friends routes
    path("friends/", include("friends.urls")),

    # Notifications
    path("notifications/", include("notifications.urls")),
    path("api/", include("api.urls")), 
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
