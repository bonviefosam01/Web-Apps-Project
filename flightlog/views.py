from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login, logout
from flightlog.forms import profileForm, loginForm, ProfileCompletionForm
from django.contrib.auth.models import User
# Unit, Mission, Flight, FlightLeg, EvaluationReport, TaskEvaluaton
from flightlog.models import Profile
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from functools import wraps
import json

# Create your views here.

# Decorator functions to check if user is admin or evaluator


def admin_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        print(f"Checking admin access for user: {request.user.username}")
        print(f"User role: {request.user.profile.role}")

        if request.user.is_authenticated and hasattr(request.user, 'profile') and request.user.profile.role == 'admin':
            print("Access granted - user is admin")
            return view_func(request, *args, **kwargs)

        print("Access denied - redirecting")
        return redirect('access_denied')
    return _wrapped_view


def evaluator_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.user.is_authenticated and hasattr(request.user, 'profile') and request.user.profile.role in ['admin', 'evaluator']:
            return view_func(request, *args, **kwargs)
        return redirect('access_denied')
    return _wrapped_view


def access_denied_view(request):
    return render(request, 'flightlog/access_denied.html')


# def is_admin(user):
#     return user.is_authenticated and hasattr(user, 'profile') and user.profile.role == 'admin'


@admin_required
def manage_users_view(request):
    # Get all users except the current user
    users = User.objects.exclude(id=request.user.id)
    return render(request, 'flightlog/manage_users.html', {'users': users})


@admin_required
def change_role_view(request, user_id):
    user = get_object_or_404(User, id=user_id)

    # Create a list of roles with selected status
    role_choices = []
    for role_value, role_display in Profile.ROLE_CHOICES:
        role_choices.append({
            'value': role_value,
            'display': role_display,
            'selected': (role_value == user.profile.role)
        })

    if request.method == 'POST':
        new_role = request.POST.get('role')

        # Validate the role
        valid_roles = [role[0] for role in Profile.ROLE_CHOICES]
        if new_role in valid_roles:
            user.profile.role = new_role
            user.profile.save()
            messages.success(request, f"Role updated for {user.username}")

        return redirect('manage_users')

    # For GET requests, show a form to select a new role
    return render(request, 'flightlog/change_role.html', {
        'user': user,
        'role_choices': role_choices
    })


def complete_profile_view(request):
    if not request.user.is_authenticated:
        return redirect('login')

    # Get the existing profile
    try:
        profile = Profile.objects.get(user=request.user)
        old_dodid = profile.dodid
    except Profile.DoesNotExist:
        return redirect('main_menu')

    if request.method == 'POST':
        form = ProfileCompletionForm(request.POST)
        if form.is_valid():
            new_dodid = form.cleaned_data['dodid']

            # If dodid is changing, we need to delete and recreate
            if old_dodid != new_dodid:
                # Store all the values
                data = form.cleaned_data
                # Delete the old profile
                profile.delete()
                # Create a new profile with the new primary key
                new_profile = Profile(
                    user=request.user,
                    **data
                )
                new_profile.save()
            else:
                # Same dodid, just update other fields
                for field, value in form.cleaned_data.items():
                    if field != 'dodid':  # Skip dodid since it's the same
                        setattr(profile, field, value)
                profile.save()

            if 'profile_incomplete' in request.session:
                del request.session['profile_incomplete']
            return redirect('main_menu')
    else:
        form = ProfileCompletionForm(instance=profile)

    return render(request, 'flightlog/complete_profile.html', {'form': form})


def login_view(request):
    context = {}
    if request.method == 'GET':
        context['form'] = loginForm()
        return render(request, 'flightlog/login.html', context=context)

    if request.method == 'POST':
        form = loginForm(request.POST)
        if form.is_valid():
            user = authenticate(username=form.cleaned_data['dodid'],
                                password=form.cleaned_data['password'])
            if user:
                login(request, user)
                return redirect('main_menu')
        context['form'] = form

    return render(request, 'flightlog/login.html', context=context)

    # return render(request, 'flightlog/main_menu.html', context=context)


def create_profile_view(request):
    context = {}
    if request.method == 'GET':
        context['form'] = profileForm()
        return render(request, 'flightlog/create_profile.html', context=context)

    form = profileForm(request.POST)
    if not form.is_valid():
        context['form'] = form
        return render(request, 'flightlog/create_profile.html', context=context)

    # User object currently filled with things about the user that never change
    new_user = User.objects.create_user(
        username=form.cleaned_data['dodid'],
        # dodid=form.cleaned_data['dodid'],
        password=form.cleaned_data['password'],
        # dob=form.cleaned_data['dob'],
        # contact=None,
        # full_name=None
    )

    new_user = authenticate(username=form.cleaned_data['dodid'],
                            password=form.cleaned_data['password'])

    new_profile = Profile(
        user=new_user,
        dodid=form.cleaned_data['dodid'],
        dob=form.cleaned_data['dob'],
        mos=form.cleaned_data['mos'],
        flt_status=form.cleaned_data['flt_status'],
        rank=form.cleaned_data['rank'],
        unit=form.cleaned_data['unit'],
        component=form.cleaned_data['component']
    )

    new_profile.save()

    return render(request, 'flightlog/main_menu.html')


def main_menu_view(request):
    print(f"Logged in user: {request.user.username}")
    print(f"User profile DODID: {request.user.profile.dodid}")
    return render(request, 'flightlog/main_menu.html')


def create_flight_view(request):
    return render(request, 'flightlog/create_flight.html')


def export_options_view(request):
    return render(request, 'flightlog/export.html')


def create_eval_view(request):
    return render(request, 'flightlog/create_eval.html')


def create_performance_view(request):
    return render(request, 'flightlog/performance_review.html')


def dashboard_view(request):
    return render(request, 'flightlog/dashboard.html')


def profile_view(request):
    return render(request, 'flightlog/view_profile.html')


def logout_view(request):
    logout(request)
    return redirect('login')
