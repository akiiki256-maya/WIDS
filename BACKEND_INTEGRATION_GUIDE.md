# Backend Integration Guide for Wids Adventures & Travels

## Database Models Created

### 1. **UserProfile**
- Extends Django User model
- Fields: phone, avatar, bio, address, city, country, social media links
- Auto-created when user registers

### 2. **Category**
- Adventure categories (Wildlife Safari, Cultural Tours, etc.)
- Fields: name, slug, description, icon, image

### 3. **Destination**
- Travel destinations
- Fields: name, country, city, description, images, location (lat/long), stats
- Tracks: total_adventures, average_rating

### 4. **Amenity**
- Adventure amenities (WiFi, AC, Swimming Pool, etc.)
- Fields: name, icon, description

### 5. **Adventure** (renamed from Tour)
- Main adventure/tour packages
- Fields:
  - Basic: title, slug, category, destination, description
  - Pricing: price, discount_price, child_price, youth_price
  - Details: duration, max_guests, min_age, difficulty
  - Location: departure/return locations and times
  - Features: amenities, included/excluded services
  - Stats: total_bookings, average_rating, total_reviews

### 6. **AdventureImage**
- Multiple images for each adventure
- Fields: adventure, image, caption, order

### 7. **AdventureItinerary**
- Day-by-day adventure plan
- Fields: adventure, day_number, title, description, accommodation, meals

### 8. **Booking**
- User bookings
- Fields:
  - booking_id (auto-generated)
  - user, adventure
  - Dates: adventure_date, adventure_time, start_date, end_date
  - Guests: adults, children, youth, total_guests
  - Pricing: calculated automatically
  - Status: pending, confirmed, approved, cancelled, completed
  - Payment: payment_status, payment_method, transaction_id

### 9. **Review**
- Adventure reviews
- Fields: adventure, user, rating (1-5), title, comment
- Detailed ratings: service, location, value, cleanliness
- Auto-updates adventure average_rating

### 10. **Favorite**
- User's favorite adventures
- Fields: user, adventure

### 11. **Blog**
- Blog posts
- Fields: title, slug, author, content, excerpt, featured_image, category, tags
- Stats: views_count, read_time

### 12. **BlogComment**
- Comments on blog posts
- Fields: blog, user, parent (for replies), comment, is_approved

### 13. **ContactMessage**
- Contact form submissions
- Fields: name, email, phone, subject, message, is_read, is_replied

### 14. **Newsletter**
- Newsletter subscriptions
- Fields: email, is_active

---

## Pages Requiring Backend Integration

### **Adventure Detail Page** (`adventure-single.html`)
**Sidebar Components:**

1. **Book This Adventure Widget**
   - Form fields: adventure_date, adventure_time
   - Ticket selection: adults, children, youth with prices
   - Extra services checkboxes
   - Total price calculation (real-time)
   - Submit to create Booking

2. **Book With Confidence Widget**
   - Static content (no backend needed)

3. **Recent Adventures Widget**
   - Query: `Adventure.objects.filter(is_active=True).order_by('-created_at')[:3]`
   - Display: image, title, rating, price

**Main Content:**
- Adventure details from Adventure model
- Image gallery from AdventureImage
- Amenities list from adventure.amenities
- Itinerary from AdventureItinerary
- Reviews from Review model
- Review form for logged-in users
- Location map (using latitude/longitude)

### **Destination Detail Page** (`single-destination.html`)
**Sidebar Components:**

1. **Destination Info Widget**
   - Total adventures count
   - Average rating
   - Popular categories in this destination

2. **Featured Adventures Widget**
   - Query: `Adventure.objects.filter(destination=destination, is_featured=True, is_active=True)[:5]`
   - Display: image, title, price, duration

3. **Quick Booking Widget**
   - Search form for adventures in this destination
   - Filters: date range, price range, category

**Main Content:**
- Destination details
- All adventures in this destination
- Destination gallery
- Map with adventure locations

### **My Booking Page** (`my-booking.html`)
**Data Required:**
- Query: `Booking.objects.filter(user=request.user).order_by('-booking_date')`
- Display for each booking:
  - Adventure image and title
  - Booking ID
  - Status (Approved, Pending, Cancelled, Completed)
  - Start/End dates
  - Total guests
  - Total price
  - Actions: View details, Cancel, Review (if completed)

### **My Profile Page** (`my-profile.html`)
**Forms:**
1. User Information Form
   - First name, last name, phone, email
   - From UserProfile model

2. Password Change Form
   - Django's built-in password change

3. Social Profile Links Form
   - Facebook, Instagram, Twitter, LinkedIn, Skype URLs
   - From UserProfile model

4. Avatar Upload
   - UserProfile.avatar field

### **My Favorites Page** (`my-favorite.html`)
**Data Required:**
- Query: `Favorite.objects.filter(user=request.user).select_related('adventure')`
- Display: adventure cards with remove button

### **My Listing Page** (`my-listing.html`)
**Data Required:**
- Query: `Adventure.objects.filter(created_by=request.user)`
- Display: user's created adventures with edit/delete options

### **Add Adventure Page** (`add-tour.html`)
**Forms:**
1. AdventureForm - main adventure details
2. AdventureImageForm - multiple images (formset)
3. AdventureItineraryForm - day-by-day plan (formset)

### **Blog Detail Page** (`blog-details.html`)
**Sidebar Components:**

1. **Recent Posts Widget**
   - Query: `Blog.objects.filter(is_published=True).order_by('-published_date')[:5]`

2. **Categories Widget**
   - Query: `Category.objects.annotate(post_count=Count('blog_posts'))`

3. **Tags Cloud Widget**
   - Extract all unique tags from Blog.tags

**Main Content:**
- Blog post details
- Author info (from UserProfile)
- Comments (BlogComment)
- Comment form for logged-in users
- Related posts

### **Blog List Page** (`blog.html`)
**Sidebar Components:**
- Same as blog detail page

**Main Content:**
- Paginated blog posts
- Search functionality
- Filter by category/tag

### **Adventure List Pages** (`archieve-tour.html`, `tour-package-v2.html`, `tour-package-v4.html`)
**Sidebar Components:**

1. **Search Widget**
   - AdventureSearchForm
   - Filters: destination, category, price range, date range

2. **Categories Widget**
   - All categories with adventure count

3. **Price Range Filter**
   - Min/max price sliders

4. **Popular Adventures Widget**
   - Query: `Adventure.objects.filter(is_active=True).order_by('-total_bookings')[:5]`

**Main Content:**
- Paginated adventure list
- Sorting options (price, rating, popularity)
- Grid/List view toggle

### **Destination List Pages** (`tour-destination-v1.html`, `tour-destination-v2.html`, `tour-destination-v3.html`)
**Data Required:**
- Query: `Destination.objects.filter(is_active=True)`
- Display: destination cards with image, name, adventure count, average rating

### **Contact Page** (`contact-us.html`)
**Form:**
- ContactForm
- Creates ContactMessage on submission
- Success message after submission

### **Newsletter Subscription** (Footer on all pages)
**Form:**
- NewsletterForm
- Creates Newsletter subscription
- AJAX submission preferred

---

## Views to Create

### Authentication Views
1. `register_view` - User registration with UserProfile creation
2. `login_view` - User login
3. `logout_view` - User logout
4. `profile_view` - View/edit user profile
5. `change_password_view` - Change password

### Adventure Views
1. `adventure_list_view` - List all adventures with filters
2. `adventure_detail_view` - Single adventure details
3. `adventure_create_view` - Create new adventure (for logged-in users)
4. `adventure_update_view` - Edit adventure
5. `adventure_delete_view` - Delete adventure
6. `adventure_search_view` - Search adventures

### Booking Views
1. `booking_create_view` - Create booking (AJAX)
2. `booking_list_view` - User's bookings
3. `booking_detail_view` - Single booking details
4. `booking_cancel_view` - Cancel booking

### Review Views
1. `review_create_view` - Add review (AJAX)
2. `review_update_view` - Edit review
3. `review_delete_view` - Delete review

### Favorite Views
1. `favorite_toggle_view` - Add/remove favorite (AJAX)
2. `favorite_list_view` - User's favorites

### Destination Views
1. `destination_list_view` - List all destinations
2. `destination_detail_view` - Single destination with adventures

### Blog Views
1. `blog_list_view` - List all blog posts
2. `blog_detail_view` - Single blog post
3. `blog_comment_create_view` - Add comment (AJAX)

### Other Views
1. `contact_view` - Contact form submission
2. `newsletter_subscribe_view` - Newsletter subscription (AJAX)
3. `dashboard_view` - User dashboard

---

## URL Patterns to Add

```python
# Authentication
path('register/', register_view, name='register'),
path('login/', login_view, name='login'),
path('logout/', logout_view, name='logout'),

# Adventures
path('adventures/', adventure_list_view, name='adventure-list'),
path('adventure/<slug:slug>/', adventure_detail_view, name='adventure-single'),
path('adventure/create/', adventure_create_view, name='adventure-create'),
path('adventure/<slug:slug>/edit/', adventure_update_view, name='adventure-edit'),
path('adventure/<slug:slug>/delete/', adventure_delete_view, name='adventure-delete'),

# Bookings
path('booking/create/<int:adventure_id>/', booking_create_view, name='booking-create'),
path('my-bookings/', booking_list_view, name='my-booking'),
path('booking/<int:booking_id>/', booking_detail_view, name='booking-detail'),
path('booking/<int:booking_id>/cancel/', booking_cancel_view, name='booking-cancel'),

# Reviews
path('review/create/<int:adventure_id>/', review_create_view, name='review-create'),

# Favorites
path('favorite/toggle/<int:adventure_id>/', favorite_toggle_view, name='favorite-toggle'),
path('my-favorites/', favorite_list_view, name='my-favorite'),

# Destinations
path('destinations/', destination_list_view, name='destination-list'),
path('destination/<slug:slug>/', destination_detail_view, name='destination-single'),

# Profile
path('profile/', profile_view, name='my-profile'),
path('profile/password/', change_password_view, name='change-password'),

# Other
path('contact/', contact_view, name='contact'),
path('newsletter/subscribe/', newsletter_subscribe_view, name='newsletter-subscribe'),
```

---

## AJAX Endpoints Needed

1. **Calculate Booking Price**
   - URL: `/api/calculate-price/`
   - Method: POST
   - Data: adventure_id, adults, children, youth, extras
   - Returns: total_price

2. **Toggle Favorite**
   - URL: `/api/favorite/toggle/<adventure_id>/`
   - Method: POST
   - Returns: {is_favorite: true/false}

3. **Submit Review**
   - URL: `/api/review/create/`
   - Method: POST
   - Data: adventure_id, rating, comment
   - Returns: review data

4. **Check Availability**
   - URL: `/api/check-availability/`
   - Method: POST
   - Data: adventure_id, date, guests
   - Returns: {available: true/false, message}

5. **Newsletter Subscribe**
   - URL: `/api/newsletter/subscribe/`
   - Method: POST
   - Data: email
   - Returns: {success: true/false, message}

---

## Template Context Processors to Add

Create `frontend/context_processors.py`:

```python
def site_settings(request):
    """Add site-wide settings to all templates"""
    from .models import Category, Destination
    
    return {
        'categories': Category.objects.filter(is_active=True),
        'popular_destinations': Destination.objects.filter(is_featured=True)[:5],
        'site_name': 'Wids Adventures & Travels',
    }
```

Add to settings.py:
```python
TEMPLATES = [
    {
        'OPTIONS': {
            'context_processors': [
                ...
                'frontend.context_processors.site_settings',
            ],
        },
    },
]
```

---

## Next Steps

1. ✅ Create all models
2. ✅ Create admin configurations
3. ✅ Create forms
4. ✅ Create signals for auto-updates
5. ⏳ Run migrations
6. ⏳ Create views
7. ⏳ Update URLs
8. ⏳ Update templates with dynamic data
9. ⏳ Add AJAX functionality
10. ⏳ Test all features
11. ⏳ Create sample data (fixtures)
12. ⏳ Add authentication middleware
13. ⏳ Add permission checks

---

## Important Notes

- All "Tour" references have been renamed to "Adventure"
- Booking automatically calculates total_price based on guests
- Reviews auto-update adventure average_rating
- User profiles are auto-created on registration
- All models have proper verbose names for admin panel
- Signals handle automatic stat updates
- Image uploads require Pillow (already installed)
