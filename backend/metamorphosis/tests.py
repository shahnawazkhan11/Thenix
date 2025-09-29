from django.test import TestCase
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Image, ImageCategory, ImageTag, ImageLike

User = get_user_model()


class ImageModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.category = ImageCategory.objects.create(
            name='Test Category',
            description='Test description'
        )
    
    def test_image_creation(self):
        image = Image.objects.create(
            title='Test Image',
            description='Test description',
            image_type='general',
            uploaded_by=self.user,
            category=self.category
        )
        self.assertEqual(str(image), 'Test Image')
        self.assertEqual(image.uploaded_by, self.user)
        self.assertEqual(image.category, self.category)
    
    def test_category_creation(self):
        self.assertEqual(str(self.category), 'Test Category')


class ImageAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.category = ImageCategory.objects.create(
            name='Test Category',
            description='Test description'
        )
        
    def test_image_list_requires_authentication(self):
        url = '/api/metamorphosis/images/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_authenticated_user_can_access_images(self):
        self.client.force_authenticate(user=self.user)
        url = '/api/metamorphosis/images/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_image_like_functionality(self):
        self.client.force_authenticate(user=self.user)
        
        # Create an image
        image = Image.objects.create(
            title='Test Image',
            description='Test description',
            image_type='general',
            uploaded_by=self.user,
            is_public=True
        )
        
        # Test liking an image
        url = f'/api/metamorphosis/images/{image.id}/like/'
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
        # Test unliking an image
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
