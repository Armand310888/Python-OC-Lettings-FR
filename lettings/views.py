"""List and detail views for lettings."""

import logging

from django.shortcuts import get_object_or_404, render

from .models import Letting

logger = logging.getLogger(__name__)


# Aenean leo magna, vestibulum et tincidunt fermentum, consectetur quis
# velit. Sed non placerat massa. Integer est nunc, pulvinar a tempor et,
# bibendum id arcu. Vestibulum ante ipsum primis in faucibus orci luctus
# et ultrices posuere cubilia curae; Cras eget scelerisque
def index(request):
    """List all available lettings.

    Args:
        request (HttpRequest): Incoming HTTP request.

    Returns:
        HttpResponse: The list of lettings or an empty list message.
    """
    lettings_list = Letting.objects.all()
    context = {'lettings_list': lettings_list}
    response = render(request, 'lettings/index.html', context)
    logger.info('Rendered lettings list with %d entries', len(lettings_list))
    return response


# Cras ultricies dignissim purus, vitae hendrerit ex varius non. In
# accumsan porta nisl id eleifend. Praesent dignissim, odio eu consequat
# pretium, purus urna vulputate arcu, vitae efficitur lacus justo nec
# purus. Aenean finibus faucibus lectus at porta. Maecenas auctor, est
# ut luctus congue, dui enim mattis enim, ac condimentum velit libero in
# magna. Suspendisse potenti. In tempus a nisi sed laoreet. Suspendisse
# porta dui eget sem accumsan interdum. Ut quis urna pellentesque justo
# mattis ullamcorper ac non tellus. In tristique mauris eu velit
# fermentum, tempus pharetra est luctus. Vivamus consequat aliquam
# libero, eget bibendum lorem. Sed non dolor risus. Mauris condimentum
# auctor elementum. Donec quis nisi ligula. Integer vehicula tincidunt
# enim, ac lacinia augue pulvinar sit amet.
def letting_detail(request, letting_id):
    """Display a letting and its address.

    Args:
        request (HttpRequest): Incoming HTTP request.
        letting_id (int): Primary key of the requested letting.

    Returns:
        HttpResponse: The letting title and full address.

    Raises:
        Http404: No letting has this ID.
    """
    letting = get_object_or_404(Letting, id=letting_id)
    context = {
        'title': letting.title,
        'address': letting.address,
    }
    return render(request, 'lettings/letting.html', context)
