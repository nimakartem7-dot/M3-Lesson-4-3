from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length = 200)
    content = models.TextField()
    published_date = models.DateField()

    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete = models.CASCADE)
    text = models.TextField()
    author = models.CharField(max_length = 100)
    created_date = models.DateField()

    def __str__(self):
        return self.author