from django.db import models


class Post(models.Model):
    """Model a Post object"""
    title = models.CharField()
    date_created = models.DateTimeField(auto_now_add=True)
    author = models.CharField(blank=True, null=True)
    body = models.TextField()

    class Meta:
        ordering = ['-date_created']

    def __str__(self):
        """Return a string representation of Post object."""
        return self.title 
