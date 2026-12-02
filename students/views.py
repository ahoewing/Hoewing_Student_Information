
from django.shortcuts import render, redirect
from .forms import StudentForm


def registration(request):
    form = StudentForm()
    return render(request, "students/registration.html", {
        "form": form
    })


def results(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            return render(request, "students/results.html", {
                "student": form.cleaned_data
            })

        return render(request, "students/registration.html", {
            "form": form
        })

    return redirect("registration")
