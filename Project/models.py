from django.db import models

# Create your models here.
#get user model

class Reply(models.Model):
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    author = models.ForeignKey('Accounts.User', on_delete=models.CASCADE, related_name='replies_by_author')
    comment = models.ForeignKey('Comment', on_delete=models.CASCADE, related_name='replies', null=True, blank=True)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, related_name='children', null=True, blank=True)
    def __str__(self):
        return f"Reply by {self.author.email} on {self.comment.id}"
class Comment(models.Model):
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    author = models.ForeignKey('Accounts.User', on_delete=models.CASCADE, related_name='comments_by_author')
    blog = models.ForeignKey('Blog', on_delete=models.CASCADE, related_name='comments')
    
    def __str__(self):
        return f"Comment by {self.author.email} on {self.blog.title}"

class Blog(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    author = models.ForeignKey('Accounts.User', on_delete=models.CASCADE, related_name='blogs')

    def __str__(self):
        return self.title


