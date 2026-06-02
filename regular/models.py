from django.db import models

class Regular_Information(models.Model):
    sex_choices=[
        'MALE','FEMALE'
    ]
    idno=models.CharField(max_length=20,unique=True,blank=True,null=True,default='')
    lastname=models.CharField(max_length=100,null=False)
    firstname=models.CharField(max_length=100,null=False)
    middlename=models.CharField(max_length=100,blank=True)
    extname=models.CharField(max_length=100,blank=True)
    birthday=models.DateField()
    sex=models.CharField(max_length=6)
    position=models.CharField(max_length=100,default='-',blank=True)
    office=models.CharField(max_length=100,default='-',blank=True)
    birthplace=models.CharField(max_length=250,default='-',blank=True)
    gsis=models.CharField(max_length=100,default='-',blank=True)
    philhealth=models.CharField(max_length=100,default='-',blank=True)
    tin=models.CharField(max_length=100,default='-',blank=True)
    pagibig=models.CharField(max_length=100,default='-',blank=True)
    sss=models.CharField(max_length=100,default='-',blank=True)
    philsys=models.CharField(max_length=100,default='-',blank=True)
    blood=models.CharField(max_length=100,default='-',blank=True)
    contact=models.CharField(max_length=100,default='-',blank=True)
    icoe=models.CharField(max_length=100,default='-',blank=True)
    icoe_address=models.CharField(max_length=100,default='-',blank=True)
    icoe_contact=models.CharField(max_length=100,default='-',blank=True)
    dateissue=models.DateField(blank=True)
    valid=models.DateField(blank=True,null=True)
    photo=models.ImageField(upload_to='jo/photo',blank=True)
    signature=models.ImageField(upload_to='jo/signature',blank=True)
    def __str__(self):
        return f'{self.firstname} {self.middlename} {self.lastname} {self.extname}'
    

