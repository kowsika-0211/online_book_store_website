from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    
    class Meta:
        verbose_name_plural = 'Categories'
        
    def __str__(self):
        return self.name

class Book(models.Model):
    category = models.ForeignKey(Category, related_name='books', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    description = models.TextField(blank=True, default="A great book to read!")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    cover_image_url = models.URLField(max_length=500, blank=True, help_text="Image URL for the book cover")
    ai_summary = models.TextField(blank=True, default="AI Summary will appear here.", help_text="AI generated summary of the book")
    stock = models.PositiveIntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
