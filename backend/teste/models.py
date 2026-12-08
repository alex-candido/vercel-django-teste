from django.db import models


class Visit(models.Model):
    visited_at = models.DateTimeField(auto_now_add=True)
