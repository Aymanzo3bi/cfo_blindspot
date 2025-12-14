from django.urls import path
from .views import (
    upload_view,
    mapping_view,
    results_view,
    questions_view,
    profile_view,
    download_pdf,
)

urlpatterns = [
    path("", upload_view),
    path("mapping/", mapping_view),
    path("results/", results_view),
    path("questions/", questions_view),
    path("profile/", profile_view),
    path("download-pdf/", download_pdf),
]
