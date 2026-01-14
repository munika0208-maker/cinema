from django.db import models


class Category(models.Model):
    title = models.CharField(max_length=200, unique=True, verbose_name='Category of Cinema')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'


class Article(models.Model):
    title = models.CharField(max_length=250)
    text = models.TextField(verbose_name='Text')
    image = models.ImageField(upload_to='photos/', null=True, blank=True)  # removed './' from upload_to
    created_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)
    views = models.IntegerField(default=0, verbose_name='Views')
    rating = models.FloatField(verbose_name='Rating')
    published_time = models.BooleanField(default=True, verbose_name='Published')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    video = models.TextField(null=True, blank=True, verbose_name='Video', default='')


    def get_photo(self):
        if self.image:
            return self.image.url
        else:
            return None



    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Article'
        verbose_name_plural = 'Articles'
