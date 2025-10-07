from django.urls import path, include
from rest_framework import routers
from configapp.views import (
    LanguageViewSet, MenuViewSet, PageViewSet, NewsViewSet,
    FacultyViewSet, DepartmentViewSet, MediaFileViewSet,
    ContactInfoViewSet, BannerViewSet
)
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework.permissions import AllowAny

router = routers.DefaultRouter()
router.register(r'languages', LanguageViewSet)
router.register(r'menus', MenuViewSet)
router.register(r'pages', PageViewSet)
router.register(r'news', NewsViewSet)
router.register(r'faculties', FacultyViewSet)
router.register(r'departments', DepartmentViewSet)
router.register(r'media-files', MediaFileViewSet)
router.register(r'contacts', ContactInfoViewSet)
router.register(r'banners', BannerViewSet)

schema_view = get_schema_view(
    openapi.Info(
        title="University CMS API",
        default_version='v1',
        description="Full CRUD API for CMS models (Language, Menu, Page, News, etc.)",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="support@example.com"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=[AllowAny],
)

urlpatterns = [
    path('api/', include(router.urls)),

    # Swagger endpoints:
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
