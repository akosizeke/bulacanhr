from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from .forms import UserRegistrationForm, ProfileForm, LoginForm
from .models import Profile
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from jobs.models import JobOffer

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        pform = ProfileForm(request.POST)
        if form.is_valid() and pform.is_valid():
            # Save user first
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # Get auto-created profile (via signals)
            user.refresh_from_db()  # para ma-load yung bagong Profile instance
            profile = user.profile

            # Update the profile fields using the pform data
            profile.phone = pform.cleaned_data.get('phone')
            profile.address = pform.cleaned_data.get('address')
            profile.role = pform.cleaned_data.get('role')
            profile.save()

            # Auto login the user
            user = authenticate(username=user.username, password=form.cleaned_data['password'])
            if user:
                login(request, user)
            return redirect('accounts:post_register_redirect')
    else:
        form = UserRegistrationForm()
        pform = ProfileForm()
    return render(request, 'accounts/register.html', {'form': form, 'pform': pform})
def post_register_redirect(request):
    # Ensure profile is complete; redirect to profile edit if incomplete
    if not request.user.is_authenticated:
        return redirect('accounts:login')
    profile, _ = Profile.objects.get_or_create(user=request.user)
    # If applicant -> profile editing then applicant dashboard
    if profile.role == 'applicant':
        return redirect('accounts:edit_profile')
    else:
        return redirect('accounts:employer_edit_profile')

def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def employer_login(request):
    # separate login page for employer; same auth but can pre-filter
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('jobs:employer_dashboard')
    else:
        form = LoginForm()
    return render(request, 'employer/employer_login.html', {'form': form})

@login_required
def edit_profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('accounts:applicant_dashboard')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'accounts/profile_form.html', {'form': form})

@login_required
def employer_edit_profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('jobs:employer_dashboard')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'employer/employer_register.html', {'form': form})

@login_required
def applicant_dashboard(request):
    profile = get_object_or_404(Profile, user=request.user)
    jobs = JobOffer.objects.all()
    return render(request, 'accounts/applicant_dashboard.html', {'profile': profile, 'jobs': jobs})

@login_required
def logout_view(request):
    logout(request)
    return redirect('home')
