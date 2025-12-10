from .models import Category

def global_context(request):
    """Add global context variables to all templates"""
    return {
        'categories': Category.objects.all()[:10],  # Limit to 10 categories for nav
    }
