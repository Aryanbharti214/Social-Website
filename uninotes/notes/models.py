from django.db import models

# Create your models here.
from django.contrib.auth import get_user_model

from classroom.models import Subject


User = get_user_model()


class Note(models.Model):

    CATEGORY_CHOICES = (

        ('notes', 'Notes'),
        ('book', 'Book'),
        ('pyq', 'PYQ'),
        ('assignment', 'Assignment'),
        ('lab', 'Lab Manual'),
    )

    title = models.CharField(max_length=255)

    description = models.TextField(blank=True)

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='notes'
    )

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    file = models.FileField(
        upload_to='notes/'
    )

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='notes'
    )

    downloads = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    
    def file_size(self):

        size = self.file.size

        if size < 1024:

            return f"{size} B"

        elif size < 1024 * 1024:

            return f"{round(size / 1024, 2)} KB"

        else:

            return f"{round(size / (1024 * 1024), 2)} MB"