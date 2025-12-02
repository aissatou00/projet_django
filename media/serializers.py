

from rest_framework import serializers

class UploadSerializer(serializers.Serializer):
    file = serializers.FileField()

class URLUploadSerializer(serializers.Serializer):
    url = serializers.URLField()
