from django.shortcuts import render, get_object_or_404, redirect
from .models import Mails
from .forms import MessageForm
from django.urls import reverse

# Create your views here.
def index(request):
    template = 'mail/index.html'
    mails = Mails.objects.select_related('sender_id', 'recipient_id')
    context = {
        'mails': mails,
    }
    return render(request, template, context)

def mail(request, id):
    template = 'mail/message_prof.html'
    message = get_object_or_404(Mails.objects.select_related('sender_id', 'recipient_id'), pk=id)
    message.is_viewed = True
    message.save(update_fields=['is_viewed'])
    context = {
        'message': message,
    }
    return render(request, template, context)

def send_message(request, id=None):
    if id is not None:
        instance = get_object_or_404(Mails, pk=id)
    else:
        instance = None
    form = MessageForm(request.POST or None, instance=instance)
    context = {'form': form}
    if form.is_valid():
        form.save()
        return redirect(reverse('mail:homepage'))

    return render(request, 'mail/send_form.html', context)


def delete(request, id):
    instance = get_object_or_404(Mails, pk=id)
    form = MessageForm(instance=instance)
    context = {'form': form}
    if request.method == 'POST':
        instance.delete()
        return redirect('mail:homepage')
    return render(request, 'mail/send_form.html', context)

def archive(request, id=None):
    if id is not None:
        message = get_object_or_404(Mails.objects.select_related('sender_id', 'recipient_id'), pk=id)
        if '/add/' in request.path:
            message.is_archive = True
        elif '/out/' in request.path:
             message.is_archive = False
        message.save(update_fields=['is_archive'])
        
    template = 'mail/archive.html'
    messages = Mails.objects.all().filter(is_archive=True)
    context = {
        'messages': messages,
    }
    return render(request, template, context)

def basket(request, id=None):
    if id is not None:
        message = get_object_or_404(Mails.objects.select_related('sender_id', 'recipient_id'), pk=id)
        if '/add/' in request.path:
            message.is_basket = True
        elif '/out/' in request.path:
             message.is_basket = False
        message.save(update_fields=['is_basket'])
    template = 'mail/archive.html'
    messages = Mails.objects.all().filter(is_basket=True)
    context = {
        'messages': messages,
    }
    return render(request, template, context)
