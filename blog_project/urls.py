# from django.contrib import admin
# from django.urls import path, include

# urlpatterns = [
#     path('admin/', admin.site.urls),

#     # Django built-in authentication URLs
#     path('accounts/', include('django.contrib.auth.urls')),

#     # Blog application URLs
#     path('', include('blog.urls')),
# ]

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('accounts/', include('django.contrib.auth.urls')),

    path('accounts/', include('users.urls')),

    path('', include('blog.urls')),
]