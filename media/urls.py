from django.urls import path
from .views import UploadView, UploadFromURLView

urlpatterns = [
    path("upload/", UploadView.as_view(), name="upload-file"),
    path("upload-url/", UploadFromURLView.as_view(), name="upload-url"),
]
