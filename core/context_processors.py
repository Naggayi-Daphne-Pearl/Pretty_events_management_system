from django.conf import settings


def branding(request):
    return {
        'COMPANY_NAME': 'Pretty Events',
        'COMPANY_LEGAL_NAME': settings.COMPANY_LEGAL_NAME,
        'COMPANY_TAGLINE': settings.COMPANY_TAGLINE,
        'COMPANY_MOTTO': settings.COMPANY_MOTTO,
        'COMPANY_ADDRESS_LINES': settings.COMPANY_ADDRESS_LINES,
        'COMPANY_TIN': settings.COMPANY_TIN,
        'COMPANY_PHONES': settings.COMPANY_PHONES,
        'COMPANY_CONTACTS': settings.COMPANY_CONTACTS,
        'COMPANY_EMAIL': settings.COMPANY_EMAIL,
        'COMPANY_WEBSITE_EMAIL': settings.COMPANY_WEBSITE_EMAIL,
        'COMPANY_LOGO_STATIC_PATH': settings.COMPANY_LOGO_STATIC_PATH,
        'COMPANY_LOGO_DARK_STATIC_PATH': settings.COMPANY_LOGO_DARK_STATIC_PATH,
        'PAYMENT_TERMS': settings.PAYMENT_TERMS,
        'BANK_ACCOUNTS': settings.BANK_ACCOUNTS,
        'CURRENCY': settings.CURRENCY,
        'EMAIL_ENABLED': settings.EMAIL_ENABLED,
    }


def navigation(request):
    """Sidebar, tabs, "+ New" menu and phone bar for the signed-in user (see core.navigation)."""
    if not getattr(request, 'user', None) or not request.user.is_authenticated:
        return {}
    from django.utils.functional import SimpleLazyObject

    from .navigation import build
    from .notifications import for_user
    context = build(request)
    # Only worked out if the page shows the bell.
    context['notifications'] = SimpleLazyObject(lambda: for_user(request.user))
    return context
