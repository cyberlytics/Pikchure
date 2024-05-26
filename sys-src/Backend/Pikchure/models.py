from django.db import models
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