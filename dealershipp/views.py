from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q
from .models import Car, Inquiry
from .forms import CarForm, InquiryForm, RegisterForm


def car_list(request):
    cars = Car.objects.filter(is_sold=False)

    # Filtering
    query = request.GET.get('q')
    fuel = request.GET.get('fuel')
    transmission = request.GET.get('transmission')
    max_price = request.GET.get('max_price')

    if query:
        cars = cars.filter(Q(make__icontains=query) | Q(model__icontains=query) | Q(description__icontains=query))
    if fuel:
        cars = cars.filter(fuel_type=fuel)
    if transmission:
        cars = cars.filter(transmission=transmission)
    if max_price:
        cars = cars.filter(price__lte=max_price)

    return render(request, 'listings/car_list.html', {'cars': cars})


def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        form = InquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.car = car
            inquiry.save()
            messages.success(request, 'Your message has been sent to the seller!')
            return redirect('car_detail', pk=car.pk)
    else:
        form = InquiryForm()

    return render(request, 'listings/car_detail.html', {'car': car, 'form': form})


@login_required
def car_create(request):
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            car = form.save(commit=False)
            car.seller = request.user
            car.save()
            messages.success(request, 'Car listed successfully!')
            return redirect('dashboard')
    else:
        form = CarForm()
    return render(request, 'listings/car_form.html', {'form': form, 'title': 'Sell a Car'})


@login_required
def car_edit(request, pk):
    car = get_object_or_404(Car, pk=pk, seller=request.user)
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()
            messages.success(request, 'Listing updated!')
            return redirect('dashboard')
    else:
        form = CarForm(instance=car)
    return render(request, 'listings/car_form.html', {'form': form, 'title': 'Edit Listing'})


@login_required
def car_delete(request, pk):
    car = get_object_or_404(Car, pk=pk, seller=request.user)
    if request.method == 'POST':
        car.delete()
        messages.success(request, 'Listing deleted.')
    return redirect('dashboard')


@login_required
def dashboard(request):
    user_cars = Car.objects.filter(seller=request.user)
    inquiries = Inquiry.objects.filter(car__seller=request.user).order_by('-created_at')
    return render(request, 'listings/dashboard.html', {
        'user_cars': user_cars,
        'inquiries': inquiries
    })


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('car_list')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})