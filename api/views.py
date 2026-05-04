from django.shortcuts import render
from rest_framework.response import Response
from api.models import *
from api.serializers import *
from rest_framework.viewsets import ModelViewSet
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.authentication import BasicAuthentication,TokenAuthentication
from rest_framework.permissions import IsAuthenticated
# Create your views here.


class UserViewSet(ModelViewSet):
    serializer_class=UserSerializer
    queryset=User.objects.all()

    def list(self,request):
        return Response(data={"msg":"Not Allowed"},status=status.HTTP_406_NOT_ACCEPTABLE)
    
    def retrive(self,request,pk=0):
        return Response(data={"msg":"Not Allowed"},status=status.HTTP_406_NOT_ACCEPTABLE)
    
    def destroy(self,request,pk=0):
        return Response(data={"msg":"Not Allowed"},status=status.HTTP_406_NOT_ACCEPTABLE)
    

class ProductViewSet(ModelViewSet):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    serializer_class = ProductSerializer
    queryset = Product.objects.all()

    def get_queryset(self):
        qs=self.queryset
        if self.request.query_params:
            qs=qs.filter(category=self.request.query_params.get('category'))
        return qs
    def create(self, request):
        return Response(data={"msg":"Not Allowed"},status=status.HTTP_406_NOT_ACCEPTABLE)
    def update(self, request):
        return Response(data={"msg":"Not Allowed"},status=status.HTTP_406_NOT_ACCEPTABLE)
    def partial_update(self, request):
        return Response(data={"msg":"Not Allowed"},status=status.HTTP_406_NOT_ACCEPTABLE)
    def destroy(self, request):
        return Response(data={"msg":"Not Allowed"},status=status.HTTP_406_NOT_ACCEPTABLE)
    
    @action(methods=["POST"],detail=True)
    def addtocart(self,request,pk=0):
        user=request.user
        product=self.get_object()
        dser=Cartserializer(data=request.data)
        if dser.is_valid():
            dser.save(user=user,product=product)
            return Response(data=dser.data,status=status.HTTP_200_OK)
        return Response(data=dser.errors,status=status.HTTP_400_BAD_REQUEST)
    
    @action(methods=["POST"],detail=True)
    def addreview(self,request,pk=0):
        user=request.user
        product=self.get_object()
        dser=ReviewSerializer(data=request.data)
        if dser.is_valid():
            dser.save(user=user,product=product)
            return Response(data=dser.data,status=status.HTTP_200_OK)
        return Response(data=dser.errors,status=status.HTTP_400_BAD_REQUEST)


class CartViewset(ModelViewSet):
    
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    
    serializer_class=Cartserializer
    queryset=Cart.objects.all()
    
    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)
    def create(self, request,pk=0):
            return Response(data={"msg":"Not allowed"},status=status.HTTP_403_FORBIDDEN)
    def update(self, request,pk=0):
            return Response(data={"msg":"Not allowed"},status=status.HTTP_403_FORBIDDEN)
    def partial_update(self, request,pk=0):
            return Response(data={"msg":"Not allowed"},status=status.HTTP_403_FORBIDDEN)    
    
    @action(methods=["POST"], detail=True)
    def placeorder(self, request, pk=0):
        user = request.user
        # 1. Get the Cart object
        cart_item = self.get_object() 
        
        # 2. Extract the Product from that Cart object
        product_to_order = cart_item.product 
        
        dser = OrderSerializer(data=request.data)
        if dser.is_valid():
            # 3. Pass the actual Product instance to the save method
            dser.save(user=user, product=product_to_order)
            
            # 4. Delete the item from cart after successful order
            cart_item.delete() 
            
            return Response(data=dser.data, status=status.HTTP_200_OK)
        
        return Response(data=dser.errors, status=status.HTTP_400_BAD_REQUEST)
    

class OrderViewset(ModelViewSet):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    serializer_class=OrderSerializer
    queryset=Order.objects.all()

    def get_queryset(self):
        qs=self.queryset.filter(user=self.request.user)
        return qs
    def create(self, request):
        return Response(data={"msg":"Not Allowed"},status=status.HTTP_406_NOT_ACCEPTABLE)
    def update(self, request):
        return Response(data={"msg":"Not Allowed"},status=status.HTTP_406_NOT_ACCEPTABLE)
    def partial_update(self, request):
        return Response(data={"msg":"Not Allowed"},status=status.HTTP_406_NOT_ACCEPTABLE)
    def destroy(self, request):
        return Response(data={"msg":"Not Allowed"},status=status.HTTP_406_NOT_ACCEPTABLE)
    
    
    @action(methods=["PATCH"],detail=True)
    def cancelorder(self,request,pk=0):
        order=self.get_object()
        order.status="Cancelled"
        order.save()
        return Response(data={"msg":"Order Cancelled"},status=status.HTTP_200_OK)
