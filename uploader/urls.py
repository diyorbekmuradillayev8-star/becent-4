from django.urls import path
from .views import ImageUploadView

urlpatterns = [
    path('upload/image-withdescription', ImageUploadView.as_view(), name='image-upload'),
]
