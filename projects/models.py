
from django.db import models


class Project(models.Model):

    STATUS_CHOICES = [
        ('planning', 'Planning'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=100)

    image = models.ImageField(
        upload_to='projects/',
        blank=True,
        null=True
    )

    technologies = models.CharField(
        max_length=300,
        blank=True,
        help_text="Example: Django, Python, Bootstrap"
    )

    github_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='planning'
    )

    featured = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-featured', '-created_at']

@property
def technology_list(self):
    return [
        item.strip()
        for item in self.technologies.split(',')
        if item.strip()
    ]
