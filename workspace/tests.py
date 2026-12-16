from rest_framework.test import APITestCase
from rest_framework import status
from .models import Task
from django.contrib.auth.models import User

# Create your tests here.
class TaskAPITests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
    def test_task_list_requires_authentication(self):
        response = self.client.get('/api/tasks/')

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )
    def test_authenticated_user_can_access_tasks(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get('/api/tasks/')

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )
    def test_task_list_returns_data(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get('/api/tasks/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsInstance(response.data, list)
    def test_nonexistent_task_returns_404(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get('/api/tasks/999/')

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )
    def test_create_task(self):
        self.client.force_authenticate(user=self.user)

        data = {
            'title': 'Automated Test Task',
            'description': 'Created through automated testing',
            'status': 'pending',
            'priority': 'high',
            'owner': self.user.id
            
        }

        response = self.client.post('/api/tasks/', data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 1)
    def test_update_task_with_patch(self):
        task = Task.objects.create(
            title='Original Task',
            description='Original description',
            status='pending',
            priority='low',
            owner=self.user
        )

        self.client.force_authenticate(user=self.user)

        data = {'status': 'completed'}

        response = self.client.patch(
            f'/api/tasks/{task.id}/',
            data,
            format='json'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        task.refresh_from_db()
        self.assertEqual(task.status, 'completed')
    def test_delete_task(self):
        task = Task.objects.create(
            title='Task to Delete',
            description='Testing DELETE API',
            status='pending',
            priority='medium',
            owner=self.user
        )

        self.client.force_authenticate(user=self.user)

        response = self.client.delete(
            f'/api/tasks/{task.id}/'
        )

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Task.objects.filter(id=task.id).exists())
    def test_update_task_with_put(self):
        task = Task.objects.create(
            title='Old Title',
            description='Old description',
            status='pending',
            priority='low',
            owner=self.user
        )

        self.client.force_authenticate(user=self.user)

        data = {
            'title': 'Updated Title',
            'description': 'Updated description',
            'status': 'completed',
            'priority': 'high',
            'owner': self.user.id,
            'due_date': None
        }

        response = self.client.put(
            f'/api/tasks/{task.id}/',
            data,
            format='json'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        task.refresh_from_db()
        self.assertEqual(task.title, 'Updated Title')
        self.assertEqual(task.status, 'completed')
    def test_user_cannot_access_another_users_task(self):
        other_user = User.objects.create_user(
        username='alice',
        password='alicepass123'
    )

        task = Task.objects.create(
            title='Alice Private Task',
            description='This belongs to Alice',
            status='pending',
            priority='high',
            owner=other_user
    )

        self.client.force_authenticate(user=self.user)

        response = self.client.get(
            f'/api/tasks/{task.id}/'
    )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
    )
    def test_user_cannot_delete_another_users_task(self):
        other_user = User.objects.create_user(
            username='alice',
            password='alicepass123'
    )

        task = Task.objects.create(
            title='Alice Private Task',
            description='This belongs to Alice',
            status='pending',
            priority='high',
            owner=other_user
    )

        self.client.force_authenticate(user=self.user)

        response = self.client.delete(
            f'/api/tasks/{task.id}/'
    )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
    )

        self.assertTrue(
            Task.objects.filter(id=task.id).exists()
    )