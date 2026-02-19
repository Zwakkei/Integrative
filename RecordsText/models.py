from django.db import models

class TextRecord(models.Model):
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Record #{self.pk}: {self.content[:50]}"

    class Meta:
        ordering = ['-created_at']

