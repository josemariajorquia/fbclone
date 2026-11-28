from django.db import models

class Profile(models.Model):
    full_name = models.CharField(max_length=100, default='Juan Dela Cruz')
    bio = models.CharField(max_length=200, blank=True, default='Living life one day at a time.')
    works_at = models.CharField(max_length=100, blank=True, default='Student')
    lives_in = models.CharField(max_length=100, blank=True, default='Carmona, Cavite')
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    cover_photo = models.ImageField(upload_to='cover_photos/', blank=True, null=True)

    def __str__(self):
        return self.full_name

class Post(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='posts')
    content = models.TextField()
    image = models.ImageField(upload_to='post_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']  

    def __str__(self):
        return self.content[:30]