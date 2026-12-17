from django.db import models

class News(models.Model):
    name = models.CharField(max_length=99)
    description = models.TextField()
    
    def __str__(self):
        return self.name
    

    
class Problem(models.Model):
    CATEGORY_CHOICES = [
        ("roads", "Дороги и тротуары"),
        ("cleaning", "Уборка и мусор"),
        ("lighting", "Освещение"),
        ("public_spaces", "Общественные пространства"),
        ("other", "Другое"),
    ]

    name = models.CharField(max_length=99)
    description = models.TextField()

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default="other"
    )

    address = models.CharField(max_length=255, blank=True)

    image = models.FileField(
        upload_to="problems/",
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name