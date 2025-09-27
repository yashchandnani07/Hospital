from django.db import models
from django.core.validators import RegexValidator
from django.contrib.auth.hashers import make_password, check_password 

# Create your models here.
 
#Only admin can add hospitals 
class hospital(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.IntegerField()
    pincode_regex = RegexValidator(regex=r'^[0-9]{6}$', message="Enter a valid Indian pincode.")
    pincode = models.CharField(max_length=6, validators=[pincode_regex])
    description = models.CharField(max_length=100)


class doctor(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(default="")
    password = models.CharField(max_length=100000)
    
    def set_password(self, password):
        self.password = make_password(password)
        
    def check_password(self, password):
        return check_password(password, self.password)
        
    gender_choices = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    gender = models.CharField(max_length=1, choices=gender_choices, default="M")
    phone_number = models.IntegerField(default=0)
    address = models.CharField(max_length=100, default="")
    specialization = models.IntegerField(default=0)
    pincode_regex = RegexValidator(regex=r'^[0-9]{6}$', message="Enter a valid Indian pincode.")
    pincode = models.CharField(max_length=6, validators=[pincode_regex], default=111111)
    age = models.PositiveIntegerField(default=0)
    experience = models.CharField(max_length=100, default="")
    isdelete = models.BooleanField(default=False)
    hospitalid = models.IntegerField(default=0)


class patient(models.Model): 
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, default="")
    age = models.PositiveIntegerField(default=0) 
    gender_choices = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    gender = models.CharField(max_length=1, choices=gender_choices, default="M")
    phone_number = models.IntegerField(default=0)
    email = models.EmailField(default="")
    password = models.CharField(max_length=100000)
    
    def set_password(self, password):
        self.password = make_password(password)
        
    def check_password(self, password):
        return check_password(password, self.password)
    
    address = models.CharField(max_length=100, default="")
    pincode_regex = RegexValidator(regex=r'^[0-9]{6}$', message="Enter a valid Indian pincode.")
    pincode = models.CharField(max_length=6, validators=[pincode_regex])
    description = models.CharField(max_length=100, default="")
    isdelete = models.BooleanField(default=False)


class appointments(models.Model):
    doctorid = models.PositiveIntegerField()
    date = models.DateField()
    morning = models.JSONField(default=list)
    afternoon = models.JSONField(default=list)
    evening = models.JSONField(default=list)


class bookedappointments(models.Model):
    bookingid = models.AutoField(primary_key=True)
    doctorid = models.PositiveIntegerField()
    patientid = models.PositiveIntegerField()
    date = models.DateField()
    time = models.TimeField(default='00:00')
    slot = models.CharField(max_length=100, default="")
    status = models.CharField(max_length=100, default='no action taken')
    description = models.CharField(max_length=100, default="")
    appointment_preference = models.CharField(max_length=100, default="")


class Admin(models.Model):
    id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    email = models.EmailField(default="")
    password = models.CharField(max_length=100000)
    
    def set_password(self, password):
        self.password = make_password(password)
        
    def check_password(self, password):
        return check_password(password, self.password)


class pending_doctors(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(default="")
    password = models.CharField(max_length=100000)
    
    def set_password(self, password):
        self.password = make_password(password)
        
    def check_password(self, password):
        return check_password(password, self.password)
        
    gender_choices = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    gender = models.CharField(max_length=1, choices=gender_choices, default="M")
    phone_number = models.IntegerField(default=0)
    address = models.CharField(max_length=100, default="")
    specialization = models.IntegerField(default=0)
    pincode_regex = RegexValidator(regex=r'^[0-9]{6}$', message="Enter a valid Indian pincode.")
    pincode = models.CharField(max_length=6, validators=[pincode_regex], default=111111)
    age = models.PositiveIntegerField(default=0)
    experience = models.CharField(max_length=100, default="")
    isdelete = models.BooleanField(default=False)
    hospitalid = models.IntegerField(default=0)