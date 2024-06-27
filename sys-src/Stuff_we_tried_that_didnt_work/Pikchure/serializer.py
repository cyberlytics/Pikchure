from django.contrib.auth.models import Group, User
from rest_framework import serializers
from Pikchure.models import RunPix2PixModel

class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ["url", "username", "email", "groups"]
        
class GroupSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Group 
        fields = ["url", "name"]

class ImageModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = RunPix2PixModel
        fields = ["input_image", "prompt", "gamma", "low_threshold", "high_threshold", "model_path", "seed"]

