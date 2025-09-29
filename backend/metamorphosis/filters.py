import django_filters
from .models import Image, ImageCategory


class ImageFilter(django_filters.FilterSet):
    """Filter for Image model"""
    image_type = django_filters.ChoiceFilter(choices=Image.IMAGE_TYPES)
    category = django_filters.ModelChoiceFilter(queryset=ImageCategory.objects.all())
    is_public = django_filters.BooleanFilter()
    uploaded_by = django_filters.NumberFilter(field_name='uploaded_by__id')
    created_after = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_before = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')
    has_likes = django_filters.BooleanFilter(method='filter_has_likes')
    min_likes = django_filters.NumberFilter(method='filter_min_likes')
    
    class Meta:
        model = Image
        fields = ['image_type', 'category', 'is_public', 'uploaded_by']
    
    def filter_has_likes(self, queryset, name, value):
        if value:
            return queryset.filter(likes__isnull=False).distinct()
        return queryset.filter(likes__isnull=True)
    
    def filter_min_likes(self, queryset, name, value):
        from django.db.models import Count
        return queryset.annotate(
            like_count=Count('likes')
        ).filter(like_count__gte=value)