from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.text import slugify
from django.urls import reverse

# User Profile Extension
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=20, blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    
    # Social Media Links
    facebook_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    skype_url = models.URLField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"
    
    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"


# Category for Adventures
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True, null=True)
    icon = models.CharField(max_length=50, blank=True, null=True, help_text="Icon class name")
    image = models.ImageField(upload_to='categories/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ['name']


# Destination
class Destination(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField()
    short_description = models.TextField(max_length=500, blank=True, null=True)
    
    # Images
    featured_image = models.ImageField(upload_to='destinations/')
    thumbnail = models.ImageField(upload_to='destinations/thumbnails/', blank=True, null=True)
    
    # Location
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    
    # Stats
    total_adventures = models.IntegerField(default=0)
    average_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.name}, {self.country}"
    
    class Meta:
        verbose_name = "Destination"
        verbose_name_plural = "Destinations"
        ordering = ['-created_at']


# Amenity
class Amenity(models.Model):
    name = models.CharField(max_length=100, unique=True)
    icon = models.CharField(max_length=50, blank=True, null=True, help_text="Icon class name")
    description = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Amenity"
        verbose_name_plural = "Amenities"
        ordering = ['name']


# Adventure Package
class Adventure(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('moderate', 'Moderate'),
        ('challenging', 'Challenging'),
        ('extreme', 'Extreme'),
    ]
    
    # Basic Info
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='adventures')
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='adventures')
    
    # Description
    description = models.TextField()
    short_description = models.TextField(max_length=500, blank=True, null=True)
    
    # Pricing
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    child_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    youth_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    
    # Adventure Details
    duration_days = models.IntegerField(default=1)
    duration_hours = models.IntegerField(default=0, blank=True, null=True)
    max_guests = models.IntegerField(default=10)
    min_age = models.IntegerField(default=0, blank=True, null=True)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='easy')
    
    # Location
    departure_location = models.CharField(max_length=300, blank=True, null=True)
    return_location = models.CharField(max_length=300, blank=True, null=True)
    departure_time = models.TimeField(blank=True, null=True)
    return_time = models.TimeField(blank=True, null=True)
    
    # Features
    amenities = models.ManyToManyField(Amenity, blank=True, related_name='adventures')
    included_services = models.TextField(blank=True, null=True, help_text="One service per line")
    excluded_services = models.TextField(blank=True, null=True, help_text="One service per line")
    
    # Images
    featured_image = models.ImageField(upload_to='tours/')
    
    # Status
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    available_from = models.DateField(blank=True, null=True)
    available_to = models.DateField(blank=True, null=True)
    
    # Stats
    total_bookings = models.IntegerField(default=0)
    average_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    total_reviews = models.IntegerField(default=0)
    
    # Meta
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_adventures')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('adventure-single', kwargs={'slug': self.slug})
    
    def get_final_price(self):
        return self.discount_price if self.discount_price else self.price
    
    def get_discount_percentage(self):
        if self.discount_price and self.price > self.discount_price:
            return int(((self.price - self.discount_price) / self.price) * 100)
        return 0
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Adventure"
        verbose_name_plural = "Adventures"
        ordering = ['-created_at']


# Adventure Images
class AdventureImage(models.Model):
    adventure = models.ForeignKey(Adventure, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='tours/gallery/')
    caption = models.CharField(max_length=200, blank=True, null=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.adventure.title} - Image {self.order}"
    
    class Meta:
        verbose_name = "Adventure Image"
        verbose_name_plural = "Adventure Images"
        ordering = ['order', 'created_at']


# Adventure Itinerary (Day by Day Plan)
class AdventureItinerary(models.Model):
    adventure = models.ForeignKey(Adventure, on_delete=models.CASCADE, related_name='itinerary')
    day_number = models.IntegerField()
    title = models.CharField(max_length=300)
    description = models.TextField()
    accommodation = models.CharField(max_length=200, blank=True, null=True)
    meals = models.CharField(max_length=200, blank=True, null=True)
    
    def __str__(self):
        return f"Day {self.day_number}: {self.title}"
    
    class Meta:
        verbose_name = "Adventure Itinerary"
        verbose_name_plural = "Adventure Itineraries"
        ordering = ['day_number']
        unique_together = ['adventure', 'day_number']


# Booking
class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('approved', 'Approved'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]
    
    # Booking Info
    booking_id = models.CharField(max_length=20, unique=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    adventure = models.ForeignKey(Adventure, on_delete=models.CASCADE, related_name='bookings')
    
    # Dates
    booking_date = models.DateTimeField(auto_now_add=True)
    adventure_date = models.DateField()
    adventure_time = models.TimeField(blank=True, null=True)
    start_date = models.DateField()
    end_date = models.DateField()
    
    # Guests
    adults = models.IntegerField(default=1, validators=[MinValueValidator(0)])
    children = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    youth = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    total_guests = models.IntegerField(default=1)
    
    # Pricing
    adult_price = models.DecimalField(max_digits=10, decimal_places=2)
    child_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    youth_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    extra_services_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Additional Info
    special_requests = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Payment
    payment_status = models.CharField(max_length=20, default='unpaid')
    payment_method = models.CharField(max_length=50, blank=True, null=True)
    transaction_id = models.CharField(max_length=100, blank=True, null=True)
    
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if not self.booking_id:
            import random
            self.booking_id = f"BK{random.randint(1000, 9999)}"
        
        self.total_guests = self.adults + self.children + self.youth
        
        # Calculate total price
        self.total_price = (
            (self.adults * self.adult_price) +
            (self.children * self.child_price) +
            (self.youth * self.youth_price) +
            self.extra_services_cost
        )
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Booking #{self.booking_id} - {self.user.username} - {self.adventure.title}"
    
    class Meta:
        verbose_name = "Booking"
        verbose_name_plural = "Bookings"
        ordering = ['-booking_date']


# Review
class Review(models.Model):
    adventure = models.ForeignKey(Adventure, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    booking = models.ForeignKey(Booking, on_delete=models.SET_NULL, null=True, blank=True, related_name='review')
    
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    title = models.CharField(max_length=200, blank=True, null=True)
    comment = models.TextField()
    
    # Detailed Ratings
    service_rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], blank=True, null=True)
    location_rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], blank=True, null=True)
    value_rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], blank=True, null=True)
    cleanliness_rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], blank=True, null=True)
    
    is_approved = models.BooleanField(default=False)
    helpful_count = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.adventure.title} ({self.rating}★)"
    
    class Meta:
        verbose_name = "Review"
        verbose_name_plural = "Reviews"
        ordering = ['-created_at']
        unique_together = ['adventure', 'user']


# Favorite
class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    adventure = models.ForeignKey(Adventure, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.adventure.title}"
    
    class Meta:
        verbose_name = "Favorite"
        verbose_name_plural = "Favorites"
        unique_together = ['user', 'adventure']
        ordering = ['-created_at']


# Blog
class Blog(models.Model):
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='blog_posts')
    
    content = models.TextField()
    excerpt = models.TextField(max_length=500, blank=True, null=True)
    
    featured_image = models.ImageField(upload_to='blog/')
    
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='blog_posts')
    tags = models.CharField(max_length=300, blank=True, null=True, help_text="Comma separated tags")
    
    read_time = models.IntegerField(default=3, help_text="Reading time in minutes")
    views_count = models.IntegerField(default=0)
    
    is_published = models.BooleanField(default=False)
    published_date = models.DateTimeField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('blog-details', kwargs={'slug': self.slug})
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Blog Post"
        verbose_name_plural = "Blog Posts"
        ordering = ['-created_at']


# Blog Comment
class BlogComment(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blog_comments')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    
    comment = models.TextField()
    is_approved = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} on {self.blog.title}"
    
    class Meta:
        verbose_name = "Blog Comment"
        verbose_name_plural = "Blog Comments"
        ordering = ['created_at']


# Contact Message
class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    subject = models.CharField(max_length=300)
    message = models.TextField()
    
    is_read = models.BooleanField(default=False)
    is_replied = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.subject}"
    
    class Meta:
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"
        ordering = ['-created_at']


# Newsletter Subscription
class Newsletter(models.Model):
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.email
    
    class Meta:
        verbose_name = "Newsletter Subscription"
        verbose_name_plural = "Newsletter Subscriptions"
        ordering = ['-subscribed_at']
