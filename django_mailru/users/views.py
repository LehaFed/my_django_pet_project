from django.shortcuts import render, get_object_or_404
from .models import Users
from mail.models import Mails
from django.db.models import Q
# Create your views here.
def profile(request, id):
    template = "users/profile.html"
    tab = request.GET.get('tab', 'sender')
    user = get_object_or_404(Users, pk=id)
    context = {
        "user": user,
    }
    if tab == 'sender':
        message = Mails.objects.all().filter(sender_id=id)
        context['messages'] = message
    if tab == 'recipient':
        message = Mails.objects.all().filter(recipient_id=id)
        context['messages'] = message
    if tab == 'all':
        message = Mails.objects.filter(Q(recipient_id=id) | Q(sender_id=id))
        context['messages'] = message

    return render(request, template, context)

