import requests
import logging
from django.conf import settings

logger = logging.getLogger(__name__)

class JSONPlaceholderAPI:
    BASE_URL = 'https://jsonplaceholder.typicode.com'
    TIMEOUT = 10
    
    def get_users(self, page=1, limit=10):
        """Fetch users from API with pagination - displays 10 items as required"""
        try:
            response = requests.get(f'{self.BASE_URL}/users', timeout=self.TIMEOUT)
            response.raise_for_status()
            
            users = response.json()
            
            # Implement client-side pagination
            start_index = (page - 1) * limit
            end_index = start_index + limit
            paginated_users = users[start_index:end_index]
            
            return {
                'users': paginated_users,
                'total': len(users),
                'page': page,
                'limit': limit,
                'total_pages': (len(users) + limit - 1) // limit
            }
            
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {e}")
            return {'error': 'Failed to connect to the API. Please try again later.'}
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return {'error': 'An unexpected error occurred.'}
    
    def get_user_detail(self, user_id):
        """Fetch detailed user information"""
        try:
            response = requests.get(f'{self.BASE_URL}/users/{user_id}', timeout=self.TIMEOUT)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed for user {user_id}: {e}")
            return {'error': f'Failed to fetch details for user {user_id}.'}
        except Exception as e:
            logger.error(f"Unexpected error for user {user_id}: {e}")
            return {'error': 'An unexpected error occurred.'}