
from django.contrib import admin
from django.urls import path, include
from news.views import NewsList, home_page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('news/', include('news.urls')),
    path('', home_page, name='home'),
]