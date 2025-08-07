from django.urls import path, include
from rest_framework import routers
from menego_app.views import (
    ClientViewSet,
    CompanyViewSet,
    DishViewSet,
    OrderViewSet,
    InventoryViewSet,
    AddressViewSet,
    RealizationTypeViewSet,
    MenuViewSet,
    GroupOfDishesViewSet,
)

router = routers.DefaultRouter()
router.register('clients', ClientViewSet)
router.register('companies', CompanyViewSet)
router.register('dishes', DishViewSet)
router.register('orders', OrderViewSet)
router.register("inventories", InventoryViewSet)
router.register('addresses', AddressViewSet)
router.register('realization-types', RealizationTypeViewSet)
router.register('menus', MenuViewSet)
router.register('groups-of-dishes', GroupOfDishesViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]

app_name = 'menego_app'
