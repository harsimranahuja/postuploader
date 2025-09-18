from django.db import models
from sorl.thumbnail import ImageField


class Post(models.Model):
    text = models.CharField(max_length=140, blank=False, null=False)
    image = ImageField()
    date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.text[0:100]  # Return the first 100 characters of the text