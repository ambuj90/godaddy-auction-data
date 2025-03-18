from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auctions/', include('auctions.urls')),  # ✅ Ensure auctions URLs are included
]
