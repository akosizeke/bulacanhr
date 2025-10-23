from django.shortcuts import render, redirect, get_object_or_404
from .models import JobOffer
from .forms import JobOfferForm
from django.contrib.auth.decorators import login_required

def job_list(request):
    jobs = JobOffer.objects.filter(is_active=True).order_by('-created_at')
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

def job_detail(request, pk):
    job = get_object_or_404(JobOffer, pk=pk)
    return render(request, 'jobs/job_detail.html', {'job': job})

@login_required
def employer_dashboard(request):
    # only employers should use this; we do a soft check
    jobs = JobOffer.objects.filter(created_by=request.user).order_by('-created_at')
    return render(request, 'employer/employer_dashboard.html', {'jobs': jobs})

@login_required
def job_create(request):
    if request.method == 'POST':
        form = JobOfferForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.created_by = request.user
            job.save()
            return redirect('jobs:employer_dashboard')
    else:
        form = JobOfferForm()
    return render(request, 'jobs/job_form.html', {'form': form})

@login_required
def job_edit(request, pk):
    job = get_object_or_404(JobOffer, pk=pk, created_by=request.user)
    if request.method == 'POST':
        form = JobOfferForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            return redirect('jobs:employer_dashboard')
    else:
        form = JobOfferForm(instance=job)
    return render(request, 'jobs/job_form.html', {'form': form, 'job': job})

@login_required
def job_delete(request, pk):
    job = get_object_or_404(JobOffer, pk=pk, created_by=request.user)
    if request.method == 'POST':
        job.delete()
        return redirect('jobs:employer_dashboard')
    return render(request, 'jobs/job_detail.html', {'job': job, 'confirm_delete': True})
