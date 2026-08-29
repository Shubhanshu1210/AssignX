from django.shortcuts import render,redirect
from .forms import ContactHome,ContactForm
# Create your views here.
from django.http import HttpResponse

def home(request):
    return render(request, 'home.html')


def details(request):
    return render(request, 'details.html')


def chat(request):
    return render(request, 'chat.html')


def contactus(request):
    return render(request, 'contactus.html')

def joinus(request):
    return render(request, 'joinus.html')

def toby(request):
    return render(request, 'toby.html')


# def contact_view(request):
#     if request.method == 'POST':
#         form = ContactHome(request.POST)
#         if form.is_valid():
#             print("Form is valid")  # Debugging: Check if the form is valid
#             form.save()
#             return redirect('success')
#         else:
#             print(form.errors)  # Debugging: Print form errors
#     else:
#         form = ContactHome()

#     return render(request, 'index.html', {'form': form})

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')  # Redirect to a success page or message
        else:
            print(form.errors)  # This will print any validation errors to the console
    else:
        form = ContactForm()

    return render(request, 'index.html', {'form': form})


def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')  # Redirect to a success page or message
        else:
            print(form.errors)  # This will print any validation errors to the console
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})

def success(request):
    return HttpResponse("Form submitted successfully!")