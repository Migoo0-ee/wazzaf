from django.shortcuts import redirect, render, get_object_or_404
from django.urls import reverse
from .models import Job
from django.core.paginator import Paginator
from django.shortcuts import render
from .form import ApplyForm, JobForm



def job_list(request):
    jobs = Job.objects.all() 

    paginator = Paginator(jobs, 2)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)


    context = {'jobs': page_obj}
    return render(request, 'jobs.html', context)


def job_detail(request, slug):
    job = get_object_or_404(Job, slug=slug)
    if request.method == "POST" : # check if the user apply job or just watch the job 
        form = ApplyForm(request.POST, request.FILES) # recieve the form 

        if form.is_valid():  # Check if the Form Is valid 
            myform = form.save(commit=False) # prepare form to be saved but don't save it now , wait 
            myform.job = job # the job in form will be taken from job_name automatic so form.job = job (job of job_details)
            myform.save() # save the function 

    else : 
        form = ApplyForm() # if status code = get or user just opened page send an empty form 
        

    context = {
        'job': job,
        'form' : form 

   }
    return render(request, 'job_details.html', context)


def add_job (request) : 
    if request.method == "POST" : 
        form = JobForm(request.POST, request.FILES)

        if form.is_valid(): 
            myform = form.save(commit=False)
            myform.owner = request.user
            myform.save()
            return redirect(reverse('job:job_list'))

            
    else :
        form = JobForm()
    return render(request, 'add_job.html', {'form': form})