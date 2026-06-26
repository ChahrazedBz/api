from django.db import models


class BlogPost(models.Model):
    title=models.CharField(max_length=100)
    content=models.TextField(max_length=500)
    published_date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.title)
