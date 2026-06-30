from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import ContactSubmissionForm


def home(request):
    return render(request, "pages/home.html")


def privacy(request):
    return render(request, "pages/privacy.html")


def terms(request):
    return render(request, "pages/terms.html")


def contact(request):
    if request.method == "POST":
        form = ContactSubmissionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(f"{reverse('contact')}?submitted=1")
    else:
        form = ContactSubmissionForm()

    submitted = request.GET.get("submitted") == "1"
    return render(
        request,
        "pages/contact.html",
        {
            "form": form,
            "submitted": submitted,
        },
    )
