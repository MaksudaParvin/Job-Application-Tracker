from django.db import models

# Create your models here.

STATUS_CHOICES = [
    ('Applied', 'Applied'),
    ('Interview', 'Interview'),
    ('Offer', 'Offer'),
    ('Accepted', 'Accepted'),
    ('Rejected', 'Rejected'),
]

class JobApplication(models.Model):
    company_name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    job_location = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2,blank=True,null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES,default='Applied')
    application_date = models.DateField()
    deadline = models.DateField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.company_name} - {self.position}"