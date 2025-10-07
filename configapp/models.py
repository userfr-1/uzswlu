from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Language(BaseModel):
    code = models.CharField(max_length=5, unique=True)  # UZ, RU, EN
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Menu(BaseModel):
    title = models.CharField(max_length=200)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, blank=True, null=True, related_name="children")
    url = models.CharField(max_length=300, blank=True, null=True)
    lang = models.ForeignKey(Language, on_delete=models.CASCADE)
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.title


class Page(BaseModel):
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE, related_name='pages')
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255, blank=True, null=True)
    slug = models.SlugField(unique=True)
    lang = models.ForeignKey(Language, on_delete=models.CASCADE)
    body = models.TextField()

    def __str__(self):
        return self.title



class News(BaseModel):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    image = models.ImageField(upload_to='news/images/')
    description = models.TextField()
    content = models.TextField()
    lang = models.ForeignKey(Language, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class Faculty(BaseModel):
    name = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='faculties/', blank=True, null=True)
    lang = models.ForeignKey(Language, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class Department(BaseModel):
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, related_name='departments')
    name = models.CharField(max_length=255)
    description = models.TextField()
    head = models.CharField(max_length=255, blank=True, null=True)
    lang = models.ForeignKey(Language, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class MediaFile(BaseModel):
    MEDIA_TYPES = (
        ('image', 'Image'),
        ('video', 'Video'),
        ('file', 'File'),
    )
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='media/')
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPES)
    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name='media_files', blank=True, null=True)

    def __str__(self):
        return f"{self.title} ({self.media_type})"


class ContactInfo(BaseModel):
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    location_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.address

class Banner(BaseModel):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='banners/')
    link = models.URLField(blank=True, null=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
