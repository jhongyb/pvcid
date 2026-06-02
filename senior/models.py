from django.db import models

gender=(('MALE','MALE'),('FEMALE',"FEMALE"))

class Senior(models.Model):
    idnumber=models.CharField(max_length=10,unique=True,null=False)
    fullname = models.CharField(max_length=100, blank=True,null=False)
    address= models.CharField(max_length=250, blank=True)
    birthplace= models.CharField(max_length=250, blank=True)
    dateofbirth=models.DateField(blank=True)
    sex=models.CharField(max_length=10,choices=gender,blank=True)
    dateissue=models.DateField()
    photo = models.ImageField(upload_to='senior/photo/',blank=True)
    signature = models.ImageField(upload_to='senior/signature/',blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Photo {self.idnumber}"