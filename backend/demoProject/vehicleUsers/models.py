from django.db import models
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError


# Create your models here.
class VehicleUser(models.Model):

    mobile_validator=RegexValidator(
        regex=r'^\d{7,15}$',
        message="mobile number must be between 7 to 15 digits and should be numbers only"
    )
    vehicle_validator=RegexValidator(
        regex=r'^[A-Z0-9]{4,15}$',
        message="vehicle number must be alphanumeric and between 4 to 15 characters"
    )
    name = models.CharField(max_length=255, db_index=True)
    email = models.EmailField(unique=True,db_index=True)
    mobile_number = models.CharField(max_length=15,db_index=True,validators=[mobile_validator])
    vehicle_number = models.CharField(unique=True,max_length=15,db_index=True,validators=[vehicle_validator])
    created_at = models.DateTimeField(auto_now_add=True)
    sync_status=models.CharField(max_length=50,default='not synced', choices=[
        ('synced','synced'),
        ('not synced','not synced'),
        ('index not created','index not created'),
        ('unknown','unknown')
    ])
    class Meta:
        ordering=['-created_at']
    def clean(self):
        super().clean()
        if self.email:
            self.email=self.email.lower().strip()
        if self.mobile_number:
            self.mobile_number=self.mobile_number.strip().replace(' ','')
            if not self.mobile_number.isdigit():
                raise ValidationError('Mobile number must contain only digits')
        if self.vehicle_number:
            self.vehicle_number=self.vehicle_number.upper().strip().replace(' ','')

    def save(self,*args,**kwargs):
        self.full_clean()
        super().save(*args,**kwargs)
    def __str__(self):
        return f"{self.name} - {self.vehicle_number}"

        


