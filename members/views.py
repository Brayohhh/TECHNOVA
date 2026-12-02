from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.urls import reverse

from .forms import MemberRegistrationForm


class MemberLoginView(LoginView):
    template_name = 'members/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse('member_dashboard')


def register(request):
    if request.user.is_authenticated:
        return redirect('member_dashboard')

    if request.method == 'POST':
        form = MemberRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Welcome to TECHNOVA!')
            return redirect('member_dashboard')
    else:
        form = MemberRegistrationForm()

    return render(request, 'members/register.html', {'form': form})


@login_required
def member_dashboard(request):
    member = getattr(request.user, 'member_profile', None)

    return render(request, 'members/dashboard.html', {
        'member': member,
    })