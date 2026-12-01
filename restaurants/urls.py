from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="restaurants"),
    path("photo/<int:pk>/", views.photo, name="restaurants_photo"),
    path("<slug:slug>/edit/", views.admin_update, name="restaurants_edit"),
    # Pages still open with a pre-2.1.0b2 script post here.
    path("<slug:slug>/owner/", views.admin_update),
]
