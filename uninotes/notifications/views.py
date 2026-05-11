from django.shortcuts import render

# Create your views here.

from django.contrib.auth.decorators import login_required

from .models import Notification


@login_required
def notifications_page(request):

    notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')

    # MARK ALL READ

    notifications.update(is_read=True)

    context = {
        'notifications': notifications
    }

    return render(
        request,
        'notifications/notifications.html',
        context
    )