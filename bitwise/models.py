from django.db import models

class NumberSet(models.Model):
    val_a = models.IntegerField()
    val_b = models.IntegerField()
    val_c = models.IntegerField()
    val_d = models.IntegerField()
    val_e = models.IntegerField()
    original_number = models.JSONField()
    warn_negative = models.JSONField()
    average = models.TextField(default="Average not available")
    number_even_or_odd = models.JSONField()
    list_numbers = models.JSONField()
    sorted_filtered = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Set on {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"
