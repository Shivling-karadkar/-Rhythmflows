from django.db import models

# Create your models here.
class StudentModel(models.Model):
    ID=models.AutoField(primary_key=True)
    Student_name=models.CharField(max_length=100)
    City=models.CharField(max_length=100)
    Address=models.TextField()
    Birthdate=models.DateField()
    IsActive=models.BooleanField()
    
    def __str__(self):
        return self.ID

    