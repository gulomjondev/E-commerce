from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.db import models

ADMIN, SELLER, CUSTOMER = 'ADMIN', 'SELLER', 'CUSTOMER'

class UserManager(BaseUserManager):

    def create_user(self, phone_number=None, email=None, password=None, **extra_fields):
        if not phone_number:
            raise ValueError("Telefon raqam kiritilishi shart")
        if not email:
            raise ValueError("Email kiritilishi shart")

        extra_fields.setdefault('username', phone_number)  

        email = self.normalize_email(email)
        user = self.model(phone_number=phone_number, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone_number=None, email=None, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('user_role', 'ADMIN')
        extra_fields.setdefault('is_verified', True)
        return self.create_user(phone_number, email, password, **extra_fields)

phone_validator = RegexValidator(
    regex=r'^\+998[0-9]{9}$',
    message="Telefon raqam +998XXXXXXXXX formatida bo'lishi kerak"
)


def validate_username(value):
    if value == '':
        raise ValidationError('Username is required.')


class User(AbstractUser):
    # Username optional qilish mumkin
    username = models.CharField(max_length=150, blank=True, null=True,validators=[validate_username])

    phone_number = models.CharField(max_length=13, unique=True,validators=[phone_validator])
    email = models.EmailField(unique=True)

    ROLE_CHOICES = (
        (ADMIN, 'Admin'),
        (SELLER, 'Seller'),
        (CUSTOMER, 'Customer'),
    )
    user_role = models.CharField(max_length=10, choices=ROLE_CHOICES, default=CUSTOMER)
    user_photo = models.ImageField(upload_to='users/', default='users/default.png')
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UserManager()
    USERNAME_FIELD = 'phone_number' #6656565
    REQUIRED_FIELDS = [] # sdsd 123456

    def __str__(self):
        return f"{self.phone_number} ({self.user_role})"

class Address(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='adresses')
    title = models.CharField(max_length=120)
    city = models.CharField(max_length=120)
    district = models.CharField(max_length=120)
    street = models.CharField(max_length=120)
    house_number = models.CharField(max_length=120)
    apartment_number = models.CharField(max_length=120,null=True,blank=True)
    zip_code = models.CharField(max_length=10,null=True,blank=True)
    is_default = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Adress'
        verbose_name_plural = 'Adresses'

    def __str__(self):
        return f"{self.user} - {self.city} - {self.street} - {self.house_number}"

    def save(self,*args,**kwargs):
        if self.is_default:
            Address.objects.filter(
                user=self.user,
                is_default=True
            ).update(is_default=False)
        super().save(*args,**kwargs)




