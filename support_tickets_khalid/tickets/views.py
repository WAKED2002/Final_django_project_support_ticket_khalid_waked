from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Ticket, Category
from .forms import TicketForm, RegisterForm


def ticket_list(request):
    if not request.user.is_authenticated:
        return redirect('/login/')
    
    tickets = Ticket.objects.filter(user=request.user)
    categories = Category.objects.filter(user=request.user)
    
    return render(request, 'tickets/ticket_list.html', {
        'tickets': tickets,
        'categories': categories,
    })


def ticket_detail(request, id):
    if not request.user.is_authenticated:
        return redirect('/login/')
    
    ticket = get_object_or_404(Ticket, id=id, user=request.user)
    
    return render(request, 'tickets/ticket_detail.html', {
        'ticket': ticket,
    })


@login_required(login_url='/login/')
def create_ticket(request):
    if request.method == 'POST':
        form = TicketForm(request.POST, user=request.user)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.user = request.user
            ticket.save()
            messages.success(request, 'Ticket created successfully!')
            return redirect('/')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = TicketForm(user=request.user)
    
    return render(request, 'tickets/create_ticket.html', {'form': form})


@login_required(login_url='/login/')
def edit_ticket(request, id):
    ticket = get_object_or_404(Ticket, id=id, user=request.user)
    
    if request.method == 'POST':
        form = TicketForm(request.POST, instance=ticket, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ticket updated successfully!')
            return redirect(f'/ticket/{id}/')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = TicketForm(instance=ticket, user=request.user)
    
    return render(request, 'tickets/edit_ticket.html', {'form': form, 'ticket': ticket})


@login_required(login_url='/login/')
def delete_ticket(request, id):
    ticket = get_object_or_404(Ticket, id=id, user=request.user)
    
    if request.method == 'POST':
        ticket.delete()
        messages.success(request, 'Ticket deleted successfully!')
        return redirect('/')
    
    return render(request, 'tickets/delete_ticket.html', {'ticket': ticket})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('/')
        else:
            messages.error(request, 'Invalid username or password!')
    
    return render(request, 'tickets/login.html')


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out!')
    return redirect('/login/')


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Account created successfully! Welcome, {user.username}!')
            return redirect('/')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = RegisterForm()
    
    return render(request, 'tickets/register.html', {'form': form})