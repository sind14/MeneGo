from rest_framework import viewsets
from menego_app.models import (
    Client,
    Company,
    Dish,
    Order,
    Inventory,
    Address,
    RealizationType,
    Menu,
    GroupsOfDishes,
)
from menego_app.serializers import (
    ClientSerializer,
    CompanySerializer,
    CompanyCreateSerializer,
    DishSerializer,
    OrderSerializer,
    OrderCreateSerializer,
    ClientCreateSerializer,
    InventorySerializer,
    AddressSerializer,
    RealizationTypeSerializer,
    MenuReadSerializer,
    MenuWriteSerializer,
    GroupsOfDishesReadSerializer,
    GroupsOfDishesWriteSerializer,
)


class BaseModelViewSet(viewsets.ModelViewSet):
    create_serializer_class = None
    read_serializer_class = None

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update'] and self.create_serializer_class:
            return self.create_serializer_class
        elif self.read_serializer_class:
            return self.read_serializer_class
        elif self.serializer_class:
            return self.serializer_class
        else:
            raise Exception("Serializer class is not defined")


class OrderViewSet(BaseModelViewSet):
    queryset = Order.objects.all()
    create_serializer_class = OrderCreateSerializer
    read_serializer_class = OrderSerializer


class CompanyViewSet(BaseModelViewSet):
    queryset = Company.objects.all()
    create_serializer_class = CompanyCreateSerializer
    read_serializer_class = CompanySerializer


class ClientViewSet(BaseModelViewSet):
    queryset = Client.objects.all()
    create_serializer_class = ClientCreateSerializer
    read_serializer_class = ClientSerializer


class MenuViewSet(BaseModelViewSet):
    queryset = Menu.objects.all()
    create_serializer_class = MenuWriteSerializer
    read_serializer_class = MenuReadSerializer


class GroupOfDishesViewSet(BaseModelViewSet):
    queryset = GroupsOfDishes.objects.all()
    create_serializer_class = GroupsOfDishesWriteSerializer
    read_serializer_class = GroupsOfDishesReadSerializer


class AddressViewSet(viewsets.ModelViewSet):
    queryset = Address.objects.all()
    serializer_class = AddressSerializer


class RealizationTypeViewSet(viewsets.ModelViewSet):
    queryset = RealizationType.objects.all()
    serializer_class = RealizationTypeSerializer


class DishViewSet(viewsets.ModelViewSet):
    queryset = Dish.objects.all()
    serializer_class = DishSerializer


class InventoryViewSet(viewsets.ModelViewSet):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer
