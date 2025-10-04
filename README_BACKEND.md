# Wids Adventures & Travels - Backend Implementation

## ✅ What Has Been Completed

### 1. **Database Models** (`frontend/models.py`)
Created 14 comprehensive models to handle all aspects of the travel booking system:

- **UserProfile** - Extended user profiles with social media links
- **Category** - Adventure categories
- **Destination** - Travel destinations with location data
- **Amenity** - Adventure amenities (WiFi, AC, etc.)
- **Adventure** - Main adventure packages (renamed from Tour)
- **AdventureImage** - Multiple images per adventure
- **AdventureItinerary** - Day-by-day adventure plans
- **Booking** - User bookings with automatic price calculation
- **Review** - Adventure reviews with ratings
- **Favorite** - User's favorite adventures
- **Blog** - Blog posts
- **BlogComment** - Blog comments with reply support
- **ContactMessage** - Contact form submissions
- **Newsletter** - Newsletter subscriptions

### 2. **Admin Panel** (`frontend/admin.py`)
Fully configured Django admin with:
- Custom list displays for all models
- Search and filter capabilities
- Inline editing for related models (images, itineraries, comments)
- Organized fieldsets for better UX
- Read-only fields for auto-calculated stats

### 3. **Forms** (`frontend/forms.py`)
Created 12 forms for user interactions:
- UserRegistrationForm
- UserLoginForm
- UserProfileForm
- AdventureForm (with all fields)
- AdventureImageForm
- AdventureItineraryForm
- BookingForm (with validation)
- ReviewForm
- BlogForm
- BlogCommentForm
- ContactForm
- NewsletterForm
- AdventureSearchForm

### 4. **Signals** (`frontend/signals.py`)
Automatic updates for:
- UserProfile creation on user registration
- Adventure rating updates when reviews are added/deleted
- Adventure booking count updates
- Destination adventure count updates

### 5. **Database Migrations**
- All migrations created and applied successfully
- Database schema is ready
- Pillow installed for image handling

### 6. **Documentation**
- **BACKEND_INTEGRATION_GUIDE.md** - Comprehensive guide covering:
  - All models and their fields
  - Pages requiring backend integration
  - Sidebar components for detail pages
  - Views to create
  - URL patterns needed
  - AJAX endpoints
  - Context processors
  - Next steps

---

## 📊 Database Schema Overview

```
User (Django built-in)
├── UserProfile (1-to-1)
├── Bookings (1-to-many)
├── Reviews (1-to-many)
├── Favorites (1-to-many)
├── Created Adventures (1-to-many)
└── Blog Posts (1-to-many)

Category
├── Adventures (1-to-many)
└── Blog Posts (1-to-many)

Destination
└── Adventures (1-to-many)

Adventure
├── Images (1-to-many)
├── Itinerary (1-to-many)
├── Bookings (1-to-many)
├── Reviews (1-to-many)
├── Favorites (1-to-many)
└── Amenities (many-to-many)

Booking
├── User (foreign key)
├── Adventure (foreign key)
└── Review (1-to-1, optional)

Blog
└── Comments (1-to-many)
```

---

## 🎯 Key Features Implemented

### Automatic Calculations
- **Booking total_price**: Automatically calculated based on adults, children, youth, and extras
- **Adventure average_rating**: Auto-updated when reviews are added/deleted
- **Adventure total_reviews**: Auto-counted
- **Adventure total_bookings**: Auto-counted
- **Destination total_adventures**: Auto-counted

### Data Integrity
- Unique constraints on critical fields
- Foreign key relationships with proper cascade rules
- Validation in forms and models
- Signals for maintaining data consistency

### Admin Features
- Inline editing for related models
- Bulk actions
- Advanced filtering and search
- Date hierarchy for bookings
- Prepopulated slugs

---

## 🔧 How to Use the Backend

### 1. Create a Superuser
```bash
cd /home/oluwa/wids/wids
source venv/bin/activate
python manage.py createsuperuser
```

### 2. Run the Development Server
```bash
python manage.py runserver 0.0.0.0:8000
```

### 3. Access the Admin Panel
Navigate to: `http://localhost:8000/admin/`

### 4. Add Sample Data
In the admin panel, create:
1. **Categories** (e.g., Wildlife Safari, Cultural Tours, Adventure Sports)
2. **Destinations** (e.g., Murchison Falls, Bwindi Forest, Lake Victoria)
3. **Amenities** (e.g., WiFi, Air Conditioning, Swimming Pool)
4. **Adventures** with:
   - Multiple images
   - Day-by-day itinerary
   - Amenities selection
5. **Blog Posts**

---

## 📝 What's Next

### Immediate Next Steps:

1. **Create Views** (`frontend/views.py`)
   - Authentication views (register, login, logout)
   - Adventure views (list, detail, create, update, delete)
   - Booking views (create, list, cancel)
   - Review views (create, update, delete)
   - Favorite views (toggle, list)
   - Blog views (list, detail, comment)
   - Profile views (view, edit, change password)

2. **Update URLs** (`wids/urls.py` and create `frontend/urls.py`)
   - Add all URL patterns for views
   - Include API endpoints for AJAX

3. **Create Context Processors** (`frontend/context_processors.py`)
   - Add site-wide data to all templates
   - Categories, popular destinations, etc.

4. **Update Templates**
   - Replace static data with dynamic data from database
   - Add template tags for common operations
   - Integrate forms into templates

5. **Add AJAX Functionality**
   - Real-time price calculation
   - Favorite toggle
   - Review submission
   - Newsletter subscription

6. **Add Authentication Middleware**
   - Protect views that require login
   - Redirect to login page
   - Permission checks

7. **Testing**
   - Test all CRUD operations
   - Test booking flow
   - Test review system
   - Test search and filters

---

## 🗂️ File Structure

```
wids/
├── frontend/
│   ├── migrations/
│   │   └── 0001_initial.py ✅
│   ├── templates/ (HTML files - already exist)
│   ├── static/ (CSS, JS, images - already exist)
│   ├── __init__.py
│   ├── admin.py ✅
│   ├── apps.py ✅
│   ├── forms.py ✅
│   ├── models.py ✅
│   ├── signals.py ✅
│   ├── views.py (needs to be updated)
│   ├── urls.py (needs to be created)
│   └── context_processors.py (needs to be created)
├── wids/
│   ├── settings.py ✅
│   ├── urls.py (needs to be updated)
│   └── wsgi.py
├── manage.py
├── db.sqlite3 ✅
├── BACKEND_INTEGRATION_GUIDE.md ✅
└── README_BACKEND.md ✅
```

---

## 🚀 Quick Start Commands

```bash
# Navigate to project
cd /home/oluwa/wids/wids

# Activate virtual environment
source venv/bin/activate

# Create superuser (if not done)
python manage.py createsuperuser

# Run server
python manage.py runserver 0.0.0.0:8000

# Access admin panel
# Open browser: http://localhost:8000/admin/

# Create migrations (if models change)
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

---

## 📦 Installed Packages

- Django 5.2.7
- Pillow 11.3.0 (for image handling)

---

## 🎨 Model Naming Convention

**Important**: All "Tour" references have been renamed to "Adventure" throughout the backend:
- `Tour` → `Adventure`
- `TourImage` → `AdventureImage`
- `TourItinerary` → `AdventureItinerary`
- `tour_date` → `adventure_date`
- `tour_time` → `adventure_time`
- `total_tours` → `total_adventures`

This makes the naming more aligned with your brand "Wids Adventures & Travels".

---

## 💡 Tips for Development

1. **Always activate the virtual environment** before running Django commands
2. **Use the admin panel** to add initial data and test models
3. **Check the BACKEND_INTEGRATION_GUIDE.md** for detailed information on what needs to be integrated
4. **Test each feature** in the admin panel before integrating into templates
5. **Use Django shell** for quick testing: `python manage.py shell`

---

## 🐛 Troubleshooting

### If you get "No module named 'django'"
```bash
source venv/bin/activate
```

### If you get image field errors
```bash
pip install Pillow
```

### If migrations fail
```bash
# Delete migrations and database
rm frontend/migrations/0001_initial.py
rm db.sqlite3

# Recreate
python manage.py makemigrations
python manage.py migrate
```

---

## 📞 Support

For any issues or questions about the backend implementation, refer to:
1. **BACKEND_INTEGRATION_GUIDE.md** - Detailed integration guide
2. **Django Documentation** - https://docs.djangoproject.com/
3. **Models in admin.py** - See how models are configured

---

**Status**: Backend models, forms, admin, and database are fully set up and ready for integration! ✅

**Next**: Create views and update templates to use dynamic data from the database.
