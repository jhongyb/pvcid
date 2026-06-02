from django.db import models

class Pwd(models.Model):
    idnumber=models.CharField(max_length=50,unique=True)
    fullname=models.CharField(max_length=250,unique=True,blank=False)
    disability=models.CharField(max_length=100,blank=False,null=False)
    address=models.CharField(max_length=500,blank=True)
    dateofbirth=models.DateField()
    sex=models.CharField(max_length=6,blank=False)
    dateissue=models.DateField()
    bloodtype=models.CharField(max_length=2,blank=True)
    guardian=models.CharField(max_length=200,blank=True)
    contact=models.CharField(max_length=11,blank=True)
    dateadded=models.DateField(auto_now_add=True)
    photo=models.ImageField(upload_to='pwd/photo',blank=True)
    signature=models.ImageField(upload_to='pwd/signature',blank=True)
    front=models.ImageField(upload_to='pwd/front',blank=True)
    back=models.ImageField(upload_to='pwd/back',blank=True)
