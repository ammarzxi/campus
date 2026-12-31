from django.urls import path
from . import views

urlpatterns = [
    path("", views.community_list),
    path("<int:community_id>/", views.community_detail),
    path("<int:community_id>/join/", views.community_join),
    path("<int:community_id>/leave/", views.community_leave),
    path("me/", views.my_communities),
]