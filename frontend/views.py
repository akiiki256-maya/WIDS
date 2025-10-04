from django.shortcuts import render
from django.views.generic import TemplateView
from django.http import HttpResponseNotFound

# Home Pages
class HomeView(TemplateView):
    template_name = 'index.html'

class Home2View(TemplateView):
    template_name = 'home2.html'

class Home3View(TemplateView):
    template_name = 'home3.html'

class Home4View(TemplateView):
    template_name = 'home4.html'

class Home5View(TemplateView):
    template_name = 'home5.html'

# About & Info Pages
class AboutUsView(TemplateView):
    template_name = 'about-us.html'

class TeamView(TemplateView):
    template_name = 'team.html'

class GalleryView(TemplateView):
    template_name = 'gallery.html'

class TermsConditionView(TemplateView):
    template_name = 'terms-condition.html'

class HelpCenterView(TemplateView):
    template_name = 'help-center.html'

# Contact Page
class ContactUsView(TemplateView):
    template_name = 'contact-us.html'

# Tour Pages
class ArchieveTourView(TemplateView):
    template_name = 'archieve-tour.html'

class TourPackageV2View(TemplateView):
    template_name = 'tour-package-v2.html'

class TourPackageV4View(TemplateView):
    template_name = 'tour-package-v4.html'

class TourSingleView(TemplateView):
    template_name = 'tour-single.html'

# Destination Pages
class TourDestinationV1View(TemplateView):
    template_name = 'tour-destination-v1.html'

class TourDestinationV2View(TemplateView):
    template_name = 'tour-destination-v2.html'

class TourDestinationV3View(TemplateView):
    template_name = 'tour-destination-v3.html'

class SingleDestinationView(TemplateView):
    template_name = 'single-destination.html'

# Blog Pages
class BlogView(TemplateView):
    template_name = 'blog.html'

class BlogDetailsView(TemplateView):
    template_name = 'blog-details.html'

# Dashboard Pages
class DashboardView(TemplateView):
    template_name = 'dashboard.html'

class MyBookingView(TemplateView):
    template_name = 'my-booking.html'

class MyListingView(TemplateView):
    template_name = 'my-listing.html'

class AddTourView(TemplateView):
    template_name = 'add-tour.html'

class MyFavoriteView(TemplateView):
    template_name = 'my-favorite.html'

class MyProfileView(TemplateView):
    template_name = 'my-profile.html'

# Authentication Pages
class LoginView(TemplateView):
    template_name = 'login.html'

class SignUpView(TemplateView):
    template_name = 'sign-up.html'

# Custom 404 Error Handler
def custom_404(request, exception):
    return render(request, '404.html', status=404)
