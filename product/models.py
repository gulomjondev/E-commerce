from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=120, unique=True)
    image = models.ImageField(upload_to='categories/', default='categories/default.png')
    parent = models.ForeignKey('self',on_delete=models.SET_NULL,related_name='children',null=True,blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(self.name)
        super().save(*args,**kwargs)

class Product(models.Model):
    name = models.CharField(max_length=120)
    category = models.ForeignKey(Category,on_delete=models.SET_NULL,related_name='products',null=True)
    description = models.TextField()
    image = models.ImageField(upload_to='products/', default='products/default.png')
    price =models.DecimalField(max_digits=5,decimal_places=2)
    rating = models.DecimalField(max_digits=5,decimal_places=2,null=True,blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name