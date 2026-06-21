from django.db import models
from django.utils.text import slugify
from django.db import models
from django.contrib.auth.models import User
JOB_TYPE = (
    ('Full Time', 'Full Time'),
    ('Part Time', 'Part Time'),
)

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Job(models.Model): 
    title = models.CharField(max_length=100, unique=True)
    owner = models.ForeignKey(User, related_name='job_owner',on_delete=models.CASCADE)
    description = models.TextField(max_length=500)
    location = models.CharField(max_length=50)
    job_type = models.CharField(choices=JOB_TYPE, max_length=50)
    published_at = models.DateTimeField(auto_now_add=True) 
    vacancy = models.IntegerField(default=1)
    salary = models.IntegerField(default=0)
    image = models.ImageField(upload_to='job_images/')
    category = models.ForeignKey(Category, related_name='job_category', on_delete=models.CASCADE)
    slug = models.SlugField(blank=True, null=True, allow_unicode=True)

    def save (self, *args, **kwargs) : 
        self.slug = slugify(self.title, allow_unicode=True)
        super(Job, self).save(*args, **kwargs)

    def __str__(self):
        return self.title
    


class Apply (models.Model) : 
     job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='apply_job')
     name = models.CharField(max_length=100)
     email = models.EmailField(unique=True)
     portfolio = models.URLField(null=True , blank=True)
     cv = models.FileField()
     cover_letter = models.TextField(max_length=500)
     

     def __str__(self):
         return self.name
     
     