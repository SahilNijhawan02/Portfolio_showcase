from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login

from .models import Portfolio
from .forms import PortfolioForm, UserRegistrationForm


def index(request):
    """Landing page."""
    return render(request, 'index.html')


def portfolio_list(request):
    """Show all portfolio entries (newest first)."""
    portfolios = Portfolio.objects.select_related("user").order_by('-created')

    # Optional: handle search query
    query = request.GET.get('q')
    if query:
        portfolios = portfolios.filter(title__icontains=query)

    return render(request, 'portfolio_list.html', {'portfolios': portfolios})


@login_required
def portfolio_create(request):
    """Create a new portfolio entry."""
    if request.method == "POST":
        form = PortfolioForm(request.POST, request.FILES)
        if form.is_valid():
            portfolio = form.save(commit=False)
            portfolio.user = request.user
            portfolio.save()
            return redirect('portfolio_list')
    else:
        form = PortfolioForm()
    return render(request, 'portfolio_form.html', {'form': form})


@login_required
def portfolio_edit(request, portfolio_id):
    """Edit an existing portfolio entry."""
    portfolio = get_object_or_404(Portfolio, pk=portfolio_id, user=request.user)
    if request.method == 'POST':
        form = PortfolioForm(request.POST, request.FILES, instance=portfolio)
        if form.is_valid():
            portfolio = form.save(commit=False)
            portfolio.user = request.user
            portfolio.save()
            return redirect('portfolio_list')
    else:
        form = PortfolioForm(instance=portfolio)
    return render(request, 'portfolio_form.html', {'form': form})


@login_required
def portfolio_delete(request, portfolio_id):
    """Delete a portfolio entry."""
    portfolio = get_object_or_404(Portfolio, pk=portfolio_id, user=request.user)
    if request.method == 'POST':
        portfolio.delete()
        return redirect('portfolio_list')
    return render(request, 'portfolio_confirm_delete.html', {'portfolio': portfolio})


def register(request):
    """User Registration."""
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(request, user)
            return redirect('portfolio_list')
    else:
        form = UserRegistrationForm()

    return render(request, 'registration/register.html', {'form': form})

def about_view(request):
    return render(request, 'about.html')
