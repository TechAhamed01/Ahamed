
from rest_framework import generics, filters
from .models import Article
from .serializers import ArticleListSerializer, ArticleDetailSerializer

class ArticleListAPIView(generics.ListAPIView):
    queryset = Article.objects.filter(is_published=True)
    serializer_class = ArticleListSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'summary', 'content']
    pagination_class = None  # add pagination if desired

class ArticleDetailAPIView(generics.RetrieveAPIView):
    queryset = Article.objects.filter(is_published=True)
    serializer_class = ArticleDetailSerializer
    lookup_field = 'slug'

# Create your views here.