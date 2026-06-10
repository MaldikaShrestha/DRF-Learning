from django.db import models

# Create your models here.
class Blogs(models.Model):
    blog_title=models.CharField(max_length=100)
    blog_content=models.TextField(max_length=250)
    
    def __str__(self):
        return self.blog_title
    
class Comment(models.Model):
    blog=models.ForeignKey(Blogs,on_delete=models.CASCADE,related_name='comments')
    comment=models.TextField(max_length=100)
    
    def __str__(self):
        return self.comment