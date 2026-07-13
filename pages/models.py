from django.db import models

class Topic(models.Model):
    title = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Idea(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='ideas')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.text[:30]}"