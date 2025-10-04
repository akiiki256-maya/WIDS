from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import (
    UserProfile, Adventure, Booking, Review, Blog, BlogComment,
    ContactMessage, Newsletter
)


# User Registration Form
class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your email*'
    }))
    first_name = forms.CharField(max_length=100, required=True, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your first name*'
    }))
    last_name = forms.CharField(max_length=100, required=True, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your last name*'
    }))
    phone = forms.CharField(max_length=20, required=False, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your phone*'
    }))
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'phone', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Choose a username*'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter your password*'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm your password*'
        })


# User Login Form
class UserLoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your username or email*'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your password*'
    }))


# User Profile Form
class UserProfileForm(forms.ModelForm):
    first_name = forms.CharField(max_length=100, required=False)
    last_name = forms.CharField(max_length=100, required=False)
    email = forms.EmailField(required=False)
    
    class Meta:
        model = UserProfile
        fields = [
            'phone', 'avatar', 'bio', 'address', 'city', 'country',
            'facebook_url', 'instagram_url', 'twitter_url', 'linkedin_url', 'skype_url'
        ]
        widgets = {
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Tell us about yourself'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Address'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'City'}),
            'country': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Country'}),
            'facebook_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'www.facebook.com/username'}),
            'instagram_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'www.instagram.com/user'}),
            'twitter_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'www.twitter.com/user'}),
            'linkedin_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'www.linkedin.com/user'}),
            'skype_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': '@skype.me/username'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.user:
            self.fields['first_name'].initial = self.instance.user.first_name
            self.fields['last_name'].initial = self.instance.user.last_name
            self.fields['email'].initial = self.instance.user.email


# Note: Adventure creation/editing is done via Django Admin only
# These forms are removed as they're not needed on the website


# Booking Form
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            'adventure_date', 'adventure_time', 'start_date', 'end_date',
            'adults', 'children', 'youth', 'special_requests'
        ]
        widgets = {
            'adventure_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'adventure_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'adults': forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'value': '1'}),
            'children': forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'value': '0'}),
            'youth': forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'value': '0'}),
            'special_requests': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Any special requests?'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        
        if start_date and end_date and end_date < start_date:
            raise forms.ValidationError("End date must be after start date.")
        
        adults = cleaned_data.get('adults', 0)
        children = cleaned_data.get('children', 0)
        youth = cleaned_data.get('youth', 0)
        
        if adults + children + youth == 0:
            raise forms.ValidationError("At least one guest is required.")
        
        return cleaned_data


# Review Form
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = [
            'rating', 'title', 'comment',
            'service_rating', 'location_rating', 'value_rating', 'cleanliness_rating'
        ]
        widgets = {
            'rating': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '5'}),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Review Title'}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Share your experience...'}),
            'service_rating': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '5'}),
            'location_rating': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '5'}),
            'value_rating': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '5'}),
            'cleanliness_rating': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '5'}),
        }


# Note: Blog creation/editing is done via Django Admin only


# Blog Comment Form
class BlogCommentForm(forms.ModelForm):
    class Meta:
        model = BlogComment
        fields = ['comment']
        widgets = {
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Write your comment here...'
            })
        }


# Contact Form
class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name*'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email*'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Phone'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subject*'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Your Message*'}),
        }


# Newsletter Form
class NewsletterForm(forms.ModelForm):
    class Meta:
        model = Newsletter
        fields = ['email']
        widgets = {
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Email Address'
            })
        }


# Search Form
class AdventureSearchForm(forms.Form):
    query = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search adventures...'
        })
    )
    destination = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Destination'
        })
    )
    category = forms.CharField(
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    min_price = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Min Price'
        })
    )
    max_price = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Max Price'
        })
    )
    date_from = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
    date_to = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
