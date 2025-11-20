from django.shortcuts import render
from django.db.models import Max, Q
from .models import Customer, Interaction
from datetime import datetime, timedelta
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

@login_required
def customer_list(request):
    if request.user.is_superuser:
        customers = Customer.objects.all()
    else:
        customers = Customer.objects.filter(sales_rep=request.user)
    
    search_query = request.GET.get('search', '')
    if search_query:
        customers = customers.filter(
            Q(first_name__icontains=search_query) | 
            Q(last_name__icontains=search_query)
        )
    
    birthday_filter = request.GET.get('birthday_week', '')
    if birthday_filter:
        today = datetime.now().date()
        start_of_week = today - timedelta(days=today.weekday())
        end_of_week = start_of_week + timedelta(days=6)
        
        customers = customers.filter(
            birth_date__month=start_of_week.month,
            birth_date__day__range=(start_of_week.day, end_of_week.day)
        )
    
    sort_by = request.GET.get('sort', 'first_name')
    if sort_by == 'company':
        customers = customers.order_by('company__name')
    elif sort_by == 'birth_date':
        customers = customers.order_by('birth_date')
    elif sort_by == 'last_interaction':
        customers = customers.annotate(
            last_interaction_date=Max('interaction__interaction_date')
        ).order_by('-last_interaction_date')
    else:
        customers = customers.order_by(sort_by)
    
    for customer in customers:
        last_interaction = Interaction.objects.filter(
            customer=customer
        ).order_by('-interaction_date').first()
        customer.last_interaction = last_interaction

    paginator = Paginator(customers, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'crm/customer_list.html', {
        'customers': page_obj,
        'search_query': search_query,
        'birthday_filter': birthday_filter,
        'sort_by': sort_by,
        'user': request.user
    })