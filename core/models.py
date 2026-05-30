from django.db import models
from django.utils.text import slugify


class SiteSettings(models.Model):
    tagline = models.CharField(
        max_length=200,
        default="Driving Somalia's Digital Transformation",
    )
    about_summary = models.TextField(
        help_text='Short description shown on the home page.',
    )
    about_full = models.TextField(
        help_text='Full about text shown on the About page.',
        blank=True,
    )
    mission = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    email = models.EmailField(default='hello@helfursad.com')
    phone = models.CharField(max_length=30, blank=True)
    address = models.CharField(max_length=255, blank=True)
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    stat_projects = models.PositiveIntegerField(default=10)
    stat_users = models.PositiveIntegerField(default=1000)
    stat_uptime = models.CharField(max_length=20, default='99.9%')
    stat_support = models.CharField(max_length=50, default='24/7')

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return 'HelFursad Site Settings'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Service(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(
        max_length=50,
        default='bi-code-slash',
        help_text='Bootstrap Icons class, e.g. bi-code-slash',
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class Project(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    short_description = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True)
    tech_stack = models.CharField(
        max_length=255,
        help_text='Comma-separated technologies, e.g. Django, React, PostgreSQL',
    )
    project_url = models.URLField(blank=True, verbose_name='Live URL')
    github_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_tech_list(self):
        return [t.strip() for t in self.tech_stack.split(',') if t.strip()]


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} — {self.subject}'
