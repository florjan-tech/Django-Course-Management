from django.db import models
class Books(models.Model):

  title = models.CharField(max_length=100)
  author = models.CharField(max_length=100)
  isbn = models.IntegerField()
  published_date = models.DateField()
  total_copies = models.IntegerField()
  available_copies = models.IntegerField()



