from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # This single line handles ALL of our API urls.
    path('api/', include('api.urls')),
]