from django.db import models
from django.contrib.auth.models import User
import PIL

# Create your models here.
class RunPix2PixModel(models.Model):
    input_image = models.ImageField(upload_to="input_images/")
    prompt = models.TextField()
    gamma = models
    low_threshold = 100
    high_threshold=200
    model_path=""
    seed= models.IntegerField()

class PermissionUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
