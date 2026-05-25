from django.urls import path
from foodorderApp.views import *

from django.conf import settings
from django.conf.urls.static import static







urlpatterns = [
  
  path("fetch_all_meals/",fetch_all_meals,name='fetch_all_meals'),
  path('orders/', create_order, name='create_order'),
  path('login/', login, name='login'),
    path('add-item/', add_food_item, name='add-food-item'),
    path('delete-item/<str:item_id>/', delete_food_item, name='delete-food-item'),
    path('update-item/<str:item_id>/', update_food_item, name='update-food-item'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


