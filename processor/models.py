from django.db import models

class Execution(models.Model):
    input_file = models.FileField(upload_to='inputs/')
    output_file = models.FileField(upload_to='outputs/', null=True, blank=True)

    status = models.CharField(max_length=20, default='PENDING')
    input_rows = models.IntegerField(default=0)
    output_rows = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Execution {self.id} - {self.status}"