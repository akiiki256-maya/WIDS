"""
URL configuration for wids project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from frontend.views import (
    HomeView, Home2View, Home3View, Home4View, Home5View,
    AboutUsView, TeamView, GalleryView, TermsConditionView, HelpCenterView,
    ContactUsView,
    ArchieveTourView, TourPackageV2View, TourPackageV4View, TourSingleView,
    TourDestinationV1View, TourDestinationV2View, TourDestinationV3View, SingleDestinationView,
    BlogView, BlogDetailsView,
    DashboardView, MyBookingView, MyListingView, AddTourView, MyFavoriteView, MyProfileView,
    LoginView, SignUpView
)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Home Pages
    path('', HomeView.as_view(), name='home'),
    path('home2/', Home2View.as_view(), name='home2'),
    path('home3/', Home3View.as_view(), name='home3'),
    path('home4/', Home4View.as_view(), name='home4'),
    path('home5/', Home5View.as_view(), name='home5'),
    
    # About & Info Pages
    path('about/', AboutUsView.as_view(), name='about'),
    path('team/', TeamView.as_view(), name='team'),
    path('gallery/', GalleryView.as_view(), name='gallery'),
    path('terms-condition/', TermsConditionView.as_view(), name='terms-condition'),
    path('help-center/', HelpCenterView.as_view(), name='help-center'),
    
    # Contact Page
    path('contact/', ContactUsView.as_view(), name='contact'),
    
    # Tour Pages
    path('archieve-tour/', ArchieveTourView.as_view(), name='archieve-tour'),
    path('tour-package-v2/', TourPackageV2View.as_view(), name='tour-package-v2'),
    path('tour-package-v4/', TourPackageV4View.as_view(), name='tour-package-v4'),
    path('tour-single/', TourSingleView.as_view(), name='tour-single'),
    
    # Destination Pages
    path('tour-destination-v1/', TourDestinationV1View.as_view(), name='tour-destination-v1'),
    path('tour-destination-v2/', TourDestinationV2View.as_view(), name='tour-destination-v2'),
    path('tour-destination-v3/', TourDestinationV3View.as_view(), name='tour-destination-v3'),
    path('single-destination/', SingleDestinationView.as_view(), name='single-destination'),
    
    # Blog Pages
    path('blog/', BlogView.as_view(), name='blog'),
    path('blog-details/', BlogDetailsView.as_view(), name='blog-details'),
    
    # Dashboard Pages
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('my-booking/', MyBookingView.as_view(), name='my-booking'),
    path('my-listing/', MyListingView.as_view(), name='my-listing'),
    path('add-tour/', AddTourView.as_view(), name='add-tour'),
    path('my-favorite/', MyFavoriteView.as_view(), name='my-favorite'),
    path('my-profile/', MyProfileView.as_view(), name='my-profile'),
    
    # Authentication Pages
    path('login/', LoginView.as_view(), name='login'),
    path('sign-up/', SignUpView.as_view(), name='sign-up'),
]

# Custom error handlers
handler404 = 'frontend.views.custom_404'

# Serve static and media files in development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
