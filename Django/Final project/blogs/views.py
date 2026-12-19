from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .forms import ProfileMaker, ProfileTagFilter, OfferForm
from .models import Profile, CompanyOffer
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import logout


def post_list(request):
    profiles = Profile.objects.all()
    return render(request, 'blog/post_list.html', {'profiles': profiles})


def post_detail(request, pk):
    profiles = get_object_or_404(Profile, pk=pk)
    return render(request, 'blog/post_detail.html', {'profiles': profiles})

@login_required
def post_new(request):
    if request.method == "POST":
        form = ProfileMaker(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.userName =  request.user
            post.published_date = timezone.now()
            post.save()
            form.save_m2m()
            return redirect('post_detail', pk=post.pk)
    else:
        form = ProfileMaker()
    return render(request, 'blog/post_edit.html', {'form': form})


def filter(request):
    form = ProfileTagFilter()
    return render(request, 'blog/filter.html', {'checks': form})


def filtered_list(request):
    form = ProfileTagFilter(request.GET)
    if form.is_valid():
        data = form.cleaned_data['tags']

        profiles = Profile.objects.all()
        for dat in data :
            profiles = profiles.filter(tags=dat)
        return render(request, 'blog/filtered_list.html', {'filtered': profiles}) 
    else:
        profiles = Profile.objects.all()
    return render(request, 'blog/filtered_list.html', {'filtered': profiles})

@login_required
def send_offer_to_profile(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    if request.method == "POST":
        form = OfferForm(request.POST)
        if form.is_valid():
            offer = form.save(commit=False)
            offer.offer = profile
            offer.save()
            return redirect('post_detail', pk=profile.pk)
    else:
        form = OfferForm()
    return render(request, 'blog/send_offer_to_profile.html', {'form': form})

@login_required
def profile_remove(request, pk):
    profile = get_object_or_404(Profile, pk=pk, userName=request.user)
    if request.method=='POST':
        profile.delete()
    return redirect('post_list')


def create_profile(request):
    if request.method=='POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'blog/register.html', {'form': form})


def offer_detail(request, pk):
    detail = get_object_or_404(CompanyOffer, pk=pk)
    return render(request, 'blog/offer_detail.html', {'detail': detail})