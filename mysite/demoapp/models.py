from django.db import models

# Create your models here.
class Question(models.Model):  
    question_text = models.CharField(max_length=200)
    pub_data = models.DateTimeField("data published")
class StudentName(models.Model):  
    question_text = models.CharField(max_length=200)
    pub_data = models.DateTimeField("data published")

class StudentInfo(models.Model):
    studentName = models.CharField(max_length=200)
    studentmobileno = models.BigIntegerField()
    studentbranchname = models.CharField(max_length=20)
    studentcollegename = models.CharField(max_length=100)
