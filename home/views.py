from django.shortcuts import render
from .forms import ContactForm
from .models import Contact


def home(request):

    form = ContactForm()

    if request.method == 'POST':

        form = ContactForm(request.POST)

        if form.is_valid():

            Contact.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                phone=form.cleaned_data['phone'],
                message=form.cleaned_data['message']
            )

            return render(request, 'home.html', {
                'form': ContactForm(),
                'success': True
            })

    return render(request, 'home.html', {
        'form': form
    })