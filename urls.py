from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("jobs/<int:pk>/", views.job_detail, name="job_detail"),
    path("register/", views.register, name="register"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("profile/", views.profile_edit, name="profile_edit"),
    path("jobs/<int:pk>/apply/", views.apply_job, name="apply_job"),
    path("jobs/<int:pk>/save/", views.save_job, name="save_job"),
    path("employer/jobs/new/", views.job_create, name="job_create"),
    path("employer/jobs/<int:pk>/edit/", views.job_edit, name="job_edit"),
    path("employer/applications/<int:pk>/status/", views.application_status, name="application_status"),
]
