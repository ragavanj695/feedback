from django.urls import path

from . import views

app_name = "feedback"

urlpatterns = [
    path("", views.submit_feedback, name="submit"),
    path("thank-you/<int:pk>/", views.thank_you, name="thank_you"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("tickets/", views.feedback_list, name="list"),
    path("tickets/<int:pk>/", views.feedback_detail, name="detail"),
    path("tickets/<int:pk>/edit/", views.feedback_edit, name="edit"),
    path("tickets/<int:pk>/delete/", views.feedback_delete, name="delete"),
]
