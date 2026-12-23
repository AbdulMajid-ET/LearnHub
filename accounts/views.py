from django.shortcuts import render, redirect
from .forms import RegisterForm


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")

    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {
        "form": form
    })



from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render


@login_required
@user_passes_test(lambda user: user.groups.filter(name="Admin").exists())
def admin_dashboard(request):
    return render(request, "accounts/admin_dashboard.html")


@login_required
@user_passes_test(lambda user: user.groups.filter(name="Instructor").exists())
def instructor_dashboard(request):
    return render(request, "accounts/instructor_dashboard.html")


@login_required
@user_passes_test(lambda user: user.groups.filter(name="Student").exists())
def student_dashboard(request):
    return render(request, "accounts/student_dashboard.html")
