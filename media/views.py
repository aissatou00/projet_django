from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser

from .serializers import UploadSerializer, URLUploadSerializer
from .client import imagekit  

class UploadView(APIView):
    serializer_class = UploadSerializer
    parser_classes = [MultiPartParser, FormParser]  

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        file = serializer.validated_data["file"]

        upload = imagekit.upload_file(
            file=file.read(),
            file_name=file.name,
            options={
                "tags": ["tag1", "upload_from_pc"],
                "response_fields": ["is_private_file", "tags"]
            }
        )

        return Response(upload.response_metadata.raw)


class UploadFromURLView(APIView):
    serializer_class = URLUploadSerializer

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        remote_url = serializer.validated_data["url"]

        upload = imagekit.upload_file(
            file=remote_url,
            file_name="uploaded_from_url.jpg",
            options={
                "tags": ["tag_from_url", "upload_from_url"],
                "response_fields": ["is_private_file", "tags"]
            }
        )

        return Response(upload.response_metadata.raw)
