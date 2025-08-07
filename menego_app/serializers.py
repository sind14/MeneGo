from rest_framework import serializers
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


class InventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Inventory
        fields = "__all__"


class DishSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dish
        fields = "__all__"


class GroupsOfDishesReadSerializer(serializers.ModelSerializer):
    dishes = DishSerializer(many=True, read_only=True)

    class Meta:
        model = GroupsOfDishes
        fields = ['id', 'name', 'dishes']


class GroupsOfDishesWriteSerializer(serializers.ModelSerializer):
    dishes = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Dish.objects.all()
    )

    class Meta:
        model = GroupsOfDishes
        fields = ['id', 'name', 'dishes']



class MenuReadSerializer(serializers.ModelSerializer):
    groups = GroupsOfDishesReadSerializer(many=True, read_only=True)
    class Meta:
        model = Menu
        fields = "__all__"


class MenuWriteSerializer(serializers.ModelSerializer):
    groups = serializers.PrimaryKeyRelatedField(
        queryset=GroupsOfDishes.objects.all(),
        many=True,
    )

    class Meta:
        model = Menu
        fields = "__all__"


class RealizationTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = RealizationType
        fields = "__all__"


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = "__all__"


class CompanySerializer(serializers.ModelSerializer):
    address = AddressSerializer(read_only=True, many=True)

    class Meta:
        model = Company
        fields = "__all__"


class CompanyCreateSerializer(serializers.ModelSerializer):
    address = serializers.PrimaryKeyRelatedField(queryset=Address.objects.all(), many=True)

    class Meta:
        model = Company
        fields = [
            'name',
            'nip',
            'address',
        ]

class ClientSerializer(serializers.ModelSerializer):
    companies = CompanySerializer(many=True, read_only=True)

    class Meta:
        model = Client
        fields = [
            "first_name",
            "last_name",
            "phone_num",
            "email",
            "pesel",
            "companies",
            "id",
        ]


class ClientCreateSerializer(serializers.ModelSerializer):
    companies = serializers.PrimaryKeyRelatedField(many=True, queryset=Company.objects.all())

    class Meta:
        model = Client
        fields = [
            "first_name",
            "last_name",
            "phone_num",
            "email",
            "pesel",
            "companies"
        ]


class OrderSerializer(serializers.ModelSerializer):
    order_date = serializers.DateTimeField(read_only=True)
    company = CompanySerializer(read_only=True)
    dishes = DishSerializer(many=True, read_only=True)
    inventories = InventorySerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField()
    realization_type = RealizationTypeSerializer(read_only=True)
    address = AddressSerializer(read_only=True)

    class Meta:
        model = Order
        fields = [
            "realization_type",
            "company",
            "client",
            "people_num",
            "address",
            "dishes",
            "inventories",
            "id",
            "total_price",
            "order_date",
        ]

    def get_total_price(self, obj):
        return obj.total_price


class OrderCreateSerializer(serializers.ModelSerializer):
    order_date = serializers.DateTimeField(required=False, allow_null=True)
    company = serializers.PrimaryKeyRelatedField(queryset=Company.objects.all(), required=False, allow_null=True)
    client = serializers.PrimaryKeyRelatedField(queryset=Client.objects.all())
    dishes = serializers.PrimaryKeyRelatedField(queryset=Dish.objects.all(), many=True)
    inventories = serializers.PrimaryKeyRelatedField(queryset=Inventory.objects.all(), many=True)

    class Meta:
        model = Order
        fields = [
            "order_date",
            "realization_type",
            "company",
            "client",
            "people_num",
            "address",
            "dishes",
            "inventories",
            "id",
        ]

    def validate(self, data):
        company = data.get('company')
        client = data.get('client')
        if company and client:
            if not client.companies.filter(pk=company.pk).exists():
                raise serializers.ValidationError("The selected client is not a representative of the chosen company.")
        return data
