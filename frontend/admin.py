from django.contrib import admin
from .models import (
    UserProfile, Category, Destination, Amenity, Adventure, AdventureImage, 
    AdventureItinerary, Booking, Review, Favorite, Blog, BlogComment,
    ContactMessage, Newsletter
)


# Inline Admin Classes
class AdventureImageInline(admin.TabularInline):
    model = AdventureImage
    extra = 3
    fields = ['image', 'caption', 'order']


class AdventureItineraryInline(admin.TabularInline):
    model = AdventureItinerary
    extra = 1
    fields = ['day_number', 'title', 'description', 'accommodation', 'meals']


class BlogCommentInline(admin.TabularInline):
    model = BlogComment
    extra = 0
    fields = ['user', 'comment', 'is_approved', 'created_at']
    readonly_fields = ['created_at']


# Admin Classes
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'city', 'country', 'created_at']
    list_filter = ['country', 'created_at']
    search_fields = ['user__username', 'user__email', 'phone', 'city']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'phone', 'avatar', 'bio')
        }),
        ('Location', {
            'fields': ('address', 'city', 'country')
        }),
        ('Social Media', {
            'fields': ('facebook_url', 'instagram_url', 'twitter_url', 'linkedin_url', 'skype_url'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at']


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ['name', 'country', 'city', 'total_adventures', 'average_rating', 'is_featured', 'is_active']
    list_filter = ['country', 'is_featured', 'is_active', 'created_at']
    search_fields = ['name', 'country', 'city', 'description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at', 'updated_at', 'total_adventures', 'average_rating']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'country', 'city')
        }),
        ('Description', {
            'fields': ('short_description', 'description')
        }),
        ('Images', {
            'fields': ('featured_image', 'thumbnail')
        }),
        ('Location', {
            'fields': ('address', 'latitude', 'longitude'),
            'classes': ('collapse',)
        }),
        ('Statistics', {
            'fields': ('total_adventures', 'average_rating'),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('is_featured', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Amenity)
class AmenityAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']
    search_fields = ['name']


@admin.register(Adventure)
class AdventureAdmin(admin.ModelAdmin):
    list_display = ['title', 'destination', 'category', 'price', 'discount_price', 'max_guests', 
                    'average_rating', 'total_bookings', 'is_featured', 'is_active']
    list_filter = ['category', 'destination', 'difficulty', 'is_featured', 'is_active', 'created_at']
    search_fields = ['title', 'description', 'destination__name']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['created_at', 'updated_at', 'total_bookings', 'average_rating', 'total_reviews']
    filter_horizontal = ['amenities']
    inlines = [AdventureImageInline, AdventureItineraryInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'category', 'destination', 'created_by')
        }),
        ('Description', {
            'fields': ('short_description', 'description')
        }),
        ('Pricing', {
            'fields': ('price', 'discount_price', 'child_price', 'youth_price')
        }),
        ('Adventure Details', {
            'fields': ('duration_days', 'duration_hours', 'max_guests', 'min_age', 'difficulty')
        }),
        ('Location & Timing', {
            'fields': ('departure_location', 'return_location', 'departure_time', 'return_time'),
            'classes': ('collapse',)
        }),
        ('Services', {
            'fields': ('amenities', 'included_services', 'excluded_services'),
            'classes': ('collapse',)
        }),
        ('Media', {
            'fields': ('featured_image',)
        }),
        ('Availability', {
            'fields': ('is_featured', 'is_active', 'available_from', 'available_to')
        }),
        ('Statistics', {
            'fields': ('total_bookings', 'average_rating', 'total_reviews'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(AdventureImage)
class AdventureImageAdmin(admin.ModelAdmin):
    list_display = ['adventure', 'caption', 'order', 'created_at']
    list_filter = ['created_at']
    search_fields = ['adventure__title', 'caption']


@admin.register(AdventureItinerary)
class AdventureItineraryAdmin(admin.ModelAdmin):
    list_display = ['adventure', 'day_number', 'title']
    list_filter = ['adventure']
    search_fields = ['adventure__title', 'title', 'description']
    ordering = ['adventure', 'day_number']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['booking_id', 'user', 'adventure', 'adventure_date', 'total_guests', 'total_price', 
                    'status', 'payment_status', 'booking_date']
    list_filter = ['status', 'payment_status', 'booking_date', 'adventure_date']
    search_fields = ['booking_id', 'user__username', 'user__email', 'adventure__title']
    readonly_fields = ['booking_id', 'booking_date', 'updated_at', 'total_guests', 'total_price']
    date_hierarchy = 'booking_date'
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('booking_id', 'user', 'adventure', 'booking_date')
        }),
        ('Adventure Schedule', {
            'fields': ('adventure_date', 'adventure_time', 'start_date', 'end_date')
        }),
        ('Guests', {
            'fields': ('adults', 'children', 'youth', 'total_guests')
        }),
        ('Pricing', {
            'fields': ('adult_price', 'child_price', 'youth_price', 'extra_services_cost', 'total_price')
        }),
        ('Status', {
            'fields': ('status', 'payment_status', 'payment_method', 'transaction_id')
        }),
        ('Additional Information', {
            'fields': ('special_requests',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('updated_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'adventure', 'rating', 'is_approved', 'created_at']
    list_filter = ['rating', 'is_approved', 'created_at']
    search_fields = ['user__username', 'adventure__title', 'comment']
    readonly_fields = ['created_at', 'updated_at', 'helpful_count']
    
    fieldsets = (
        ('Review Information', {
            'fields': ('adventure', 'user', 'booking')
        }),
        ('Rating', {
            'fields': ('rating', 'title', 'comment')
        }),
        ('Detailed Ratings', {
            'fields': ('service_rating', 'location_rating', 'value_rating', 'cleanliness_rating'),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('is_approved', 'helpful_count')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'adventure', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'adventure__title']
    readonly_fields = ['created_at']


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'is_published', 'views_count', 'published_date', 'created_at']
    list_filter = ['is_published', 'category', 'created_at', 'published_date']
    search_fields = ['title', 'content', 'author__username']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['created_at', 'updated_at', 'views_count']
    inlines = [BlogCommentInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'author', 'category')
        }),
        ('Content', {
            'fields': ('excerpt', 'content')
        }),
        ('Media', {
            'fields': ('featured_image',)
        }),
        ('Metadata', {
            'fields': ('tags', 'read_time', 'views_count')
        }),
        ('Publishing', {
            'fields': ('is_published', 'published_date')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(BlogComment)
class BlogCommentAdmin(admin.ModelAdmin):
    list_display = ['user', 'blog', 'is_approved', 'created_at']
    list_filter = ['is_approved', 'created_at']
    search_fields = ['user__username', 'blog__title', 'comment']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_read', 'is_replied', 'created_at']
    list_filter = ['is_read', 'is_replied', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'phone')
        }),
        ('Message', {
            'fields': ('subject', 'message')
        }),
        ('Status', {
            'fields': ('is_read', 'is_replied')
        }),
        ('Timestamp', {
            'fields': ('created_at',)
        }),
    )


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ['email', 'is_active', 'subscribed_at']
    list_filter = ['is_active', 'subscribed_at']
    search_fields = ['email']
    readonly_fields = ['subscribed_at']
