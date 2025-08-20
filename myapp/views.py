from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .services import JSONPlaceholderAPI

def user_list(request):
    """Main view that fetches and displays user data with pagination"""
    api_service = JSONPlaceholderAPI()
    
    # Get pagination parameters
    page = request.GET.get('page', 1)
    limit = 10  # Display exactly 10 items per page as required
    
    try:
        page = int(page)
    except (ValueError, TypeError):
        page = 1
    
    # Fetch data from API
    data = api_service.get_users(page=page, limit=limit)
    
    # Handle loading state
    if not data:
        return render(request, 'myapp/user_list.html', {
            'is_loading': True,
            'error': None,
            'users': [],
            'pagination': None
        })
    
    # Handle error state gracefully
    if 'error' in data:
        return render(request, 'myapp/user_list.html', {
            'error': data['error'],
            'users': [],
            'pagination': None,
            'is_loading': False
        })
    
    # Create pagination context (BONUS: Pagination feature)
    pagination = {
        'current_page': data['page'],
        'total_pages': data['total_pages'],
        'total_items': data['total'],
        'has_previous': data['page'] > 1,
        'has_next': data['page'] < data['total_pages'],
        'previous_page': data['page'] - 1 if data['page'] > 1 else None,
        'next_page': data['page'] + 1 if data['page'] < data['total_pages'] else None,
    }
    
    return render(request, 'myapp/user_list.html', {
        'users': data['users'],
        'pagination': pagination,
        'error': None,
        'is_loading': False
    })

def user_detail(request, user_id):
    """Detail view for individual user"""
    api_service = JSONPlaceholderAPI()
    
    # Handle loading state
    user_data = api_service.get_user_detail(user_id)
    
    if 'error' in user_data:
        return render(request, 'myapp/user_detail.html', {
            'error': user_data['error'],
            'user': None,
            'is_loading': False
        })
    
    return render(request, 'myapp/user_detail.html', {
        'user': user_data,
        'error': None,
        'is_loading': False
    })