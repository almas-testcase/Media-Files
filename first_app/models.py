from django.db import models

# Create your models here.
class PostModel(models.Model):
    name = models.CharField(max_length=30)
    age = models.IntegerField()
    Profession = models.CharField(max_length=40)
    Text = models.TextField()
    image = models.ImageField(upload_to='employee_images/' , null=True, blank=True)  # 📸 This is key


    def __str__(self):
        return f"{self.name}"
