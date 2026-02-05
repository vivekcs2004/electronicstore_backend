from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions

from products.serialzers import ElectronicProductSerializer
from products.serialzers import UserSerializer

from products.models import ElectronicProduct
from django.contrib.auth.models import User


class ElectronicProductCreateListView(APIView):

    authentication_classes = [authentication.BasicAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def post(self,request,*args,**kwargs):

        

        data =request.data

       

        serializer_instance = ElectronicProductSerializer(data=data)

       

        if serializer_instance.is_valid():

           

            ElectronicProduct.objects.create(**data)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
    

    def get(self,request,*args,**kwargs):

        qs = ElectronicProduct.objects.all()

        serializer_instance = ElectronicProductSerializer(qs,many=True)

        return Response(data=serializer_instance.data) 


class ElectronicProductRetrieveUpdateDeleteView(APIView):

    authentication_classes = [authentication.BasicAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        qs = ElectronicProduct.objects.get(id=id)

        serializer_instance = ElectronicProductSerializer(qs) 

        return Response(data=serializer_instance.data)    
    

    def put(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        serializer_instance = ElectronicProductSerializer(data=request.data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            ElectronicProduct.objects.filter(id=id).update(**cleaned_data)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        
    def delete(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        ElectronicProduct.objects.filter(id=id).delete()

        return Response({"message":"deleted"})
    

class SignUpView(APIView):

    def post(self,request,*args,**kwargs):

        data = request.data

        serializer_instance = UserSerializer(data=data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            User.objects.create_user(**cleaned_data)

            return Response(data=serializer_instance.data)
        else:
            return Response(data=serializer_instance.errors)