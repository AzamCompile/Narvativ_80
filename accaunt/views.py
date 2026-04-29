from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test

@login_required
def profile(request):
    return render(request, 'profile.html')


def is_manager(user):
    return user.groups.filter(name='Managers').exists()


@user_passes_test(is_manager)
def manager_panel(request):
    return render(request, 'manager.html')