from django.urls import path

from . import views

app_name = "profiles"

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", views.ProfileLoginView.as_view(), name="login"),
    path("logout/", views.ProfileLogoutView.as_view(), name="logout"),
    path("me/edit/", views.profile_edit, name="edit"),
    path("players/<uuid:public_id>/media/<str:kind>/", views.profile_media, name="media"),
    path("players/<uuid:public_id>/", views.profile_detail, name="detail"),
]
