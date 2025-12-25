from rest_framework import serializers
from .models import ImageDescription
import requests
from django.core.files.base import ContentFile

class ImageDescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageDescription
        fields = ['description', 'image']

    def to_internal_value(self, data):
        # Handle string input for image (assume it's a URL)
        if 'image' in data and isinstance(data['image'], str):
            image_url = data['image']
            try:
                response = requests.get(image_url)
                response.raise_for_status()
                # Create a ContentFile from the response content
                file_name = image_url.split("/")[-1].split("?")[0]
                if not file_name:
                    file_name = "downloaded_image.jpg"
                data = data.copy()
                data['image'] = ContentFile(response.content, name=file_name)
            except Exception as e:
                raise serializers.ValidationError({"image": f"Failed to download image: {str(e)}"})
        
        return super().to_internal_value(data)
