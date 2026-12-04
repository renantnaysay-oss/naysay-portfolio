from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "RENANT N. MATILLANO · Portfolio Admin"
admin.site.site_title = "Renant Matillano Portfolio Admin"
admin.site.index_title = "Contact Messages & Site Management"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("portfolio.urls")),
]
