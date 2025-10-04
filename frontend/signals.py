from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.db.models import Avg
from .models import UserProfile, Review, Booking, Adventure


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Create UserProfile when a new User is created"""
    if created:
        UserProfile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Save UserProfile when User is saved"""
    if hasattr(instance, 'profile'):
        instance.profile.save()


@receiver(post_save, sender=Review)
def update_adventure_rating(sender, instance, **kwargs):
    """Update adventure average rating when a review is added/updated"""
    if instance.is_approved:
        adventure = instance.adventure
        reviews = Review.objects.filter(adventure=adventure, is_approved=True)
        avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
        adventure.average_rating = round(avg_rating, 2)
        adventure.total_reviews = reviews.count()
        adventure.save()


@receiver(post_delete, sender=Review)
def update_adventure_rating_on_delete(sender, instance, **kwargs):
    """Update adventure average rating when a review is deleted"""
    adventure = instance.adventure
    reviews = Review.objects.filter(adventure=adventure, is_approved=True)
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    adventure.average_rating = round(avg_rating, 2)
    adventure.total_reviews = reviews.count()
    adventure.save()


@receiver(post_save, sender=Booking)
def update_adventure_bookings(sender, instance, created, **kwargs):
    """Update adventure total bookings when a booking is created"""
    if created:
        adventure = instance.adventure
        adventure.total_bookings = Booking.objects.filter(adventure=adventure).count()
        adventure.save()


@receiver(post_delete, sender=Booking)
def update_adventure_bookings_on_delete(sender, instance, **kwargs):
    """Update adventure total bookings when a booking is deleted"""
    adventure = instance.adventure
    adventure.total_bookings = Booking.objects.filter(adventure=adventure).count()
    adventure.save()


@receiver(post_save, sender=Adventure)
def update_destination_adventures_count(sender, instance, created, **kwargs):
    """Update destination total adventures when an adventure is added"""
    if created:
        destination = instance.destination
        destination.total_adventures = Adventure.objects.filter(destination=destination, is_active=True).count()
        destination.save()


@receiver(post_delete, sender=Adventure)
def update_destination_adventures_count_on_delete(sender, instance, **kwargs):
    """Update destination total adventures when an adventure is deleted"""
    destination = instance.destination
    destination.total_adventures = Adventure.objects.filter(destination=destination, is_active=True).count()
    destination.save()
