from rest_framework import serializers
from .models import Image, ImageCategory, ImageTag, ImageLike


class ImageCategorySerializer(serializers.ModelSerializer):
    image_count = serializers.SerializerMethodField()
    
    class Meta:
        model = ImageCategory
        fields = ['id', 'name', 'description', 'created_at', 'image_count']
    
    def get_image_count(self, obj):
        return obj.images.count()


class ImageTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageTag
        fields = ['id', 'name', 'created_at']


class ImageSerializer(serializers.ModelSerializer):
    uploaded_by = serializers.StringRelatedField(read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    like_count = serializers.SerializerMethodField()
    is_liked = serializers.SerializerMethodField()
    tags_list = serializers.SerializerMethodField()
    
    class Meta:
        model = Image
        fields = [
            'id', 'title', 'description', 'image', 'image_type', 
            'category', 'category_name', 'uploaded_by', 'is_public', 
            'tags', 'tags_list', 'file_size', 'width', 'height',
            'created_at', 'updated_at', 'like_count', 'is_liked'
        ]
        read_only_fields = ['uploaded_by', 'file_size', 'width', 'height']
    
    def get_like_count(self, obj):
        return obj.likes.count()
    
    def get_is_liked(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.likes.filter(user=request.user).exists()
        return False
    
    def get_tags_list(self, obj):
        if obj.tags:
            return [tag.strip() for tag in obj.tags.split(',') if tag.strip()]
        return []
    
    def create(self, validated_data):
        validated_data['uploaded_by'] = self.context['request'].user
        return super().create(validated_data)


class ImageUploadSerializer(serializers.ModelSerializer):
    """Simplified serializer for image uploads"""
    class Meta:
        model = Image
        fields = ['image', 'title', 'description', 'image_type', 'category', 'is_public', 'tags']
    
    def create(self, validated_data):
        validated_data['uploaded_by'] = self.context['request'].user
        return super().create(validated_data)


class ImageLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageLike
        fields = ['id', 'user', 'image', 'created_at']
        read_only_fields = ['user']