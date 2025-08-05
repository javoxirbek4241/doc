from rest_framework import generics, mixins
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status, filters
from .models import TrainingCenter
from django.db.models import Q
from .serializers import TrainingCenterSerializer
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend

# class TrainingCenterListCreateView(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
#     queryset = TrainingCenter.objects.all()
#     serializer_class = TrainingCenterSerializer
#     filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
#     filterset_fields = ['address']
#     search_fields = ['name', 'description']
#     ordering_fields = ['name']
#     ordering = ['name']
#
#     def get(self, request, *args, **kwargs):
#         return self.list(request, *args, **kwargs)
#
#
#     def post(self, request, *args, **kwargs):
#         return self.create(request, *args, **kwargs)
#
#
# class TrainingCenterRetrieveUpdateDeleteView(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
#     queryset = TrainingCenter.objects.all()
#     serializer_class = TrainingCenterSerializer
#
#     def get(self, request, *args, **kwargs):
#         return self.retrieve(request, *args, **kwargs)
#
#     def put(self, request, *args, **kwargs):
#         return self.update(request, *args, **kwargs)
#
#     def delete(self, request, *args, **kwargs):
#         return self.destroy(request, *args, **kwargs)
# mixinsiz
#
# class TrainingCenterListCreate(GenericAPIView):
#     queryset = TrainingCenter.objects.all()
#     serializer_class = TrainingCenterSerializer
#
#     def get(self, request):
#         products = self.get_queryset()
#         address = request.GET.get('address')
#         if address:
#             products = products.filter(address=address)
#         search = request.GET.get('search')
#         if search:
#             products = products.filter(Q(name__icontains=search) | Q(description__icontains=search))
#         ordering = request.GET.get('ordering')
#         if ordering:
#             products = products.order_by(ordering)
#         serializer = self.get_serializer(products, many=True)
#         return Response(serializer.data)
#
#     def post(self, request):
#         serializer = self.get_serializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#
# class TrainingCenterRetrieveUpdateDelete(GenericAPIView):
#     queryset = TrainingCenter.objects.all()
#     serializer_class = TrainingCenterSerializer
#
#     def get_object(self, pk):
#         return get_object_or_404(self.get_queryset(), pk=pk)
#
#     def get(self, request, pk):
#         center = self.get_object(pk)
#         serializer = self.get_serializer(center)
#         return Response(serializer.data)
#
#     def put(self, request, pk):
#         center = self.get_object(pk)
#         serializer = self.get_serializer(center, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def delete(self, request, pk):
#         center = self.get_object(pk)
#         center.delete()
#         return Response({'detail': 'Deleted'}, status=status.HTTP_204_NO_CONTENT)

# APIview
# from rest_framework.response import Response
# from django.db.models import Q
# from rest_framework import status
# from rest_framework.views import APIView
#
#
#
#
# class TrainingCenterApiView(APIView):
#     def get(self, request):
#         products = TrainingCenter.objects.all()
#         address = request.GET.get('address')
#
#         if address:
#             products = products.filter(address=address)
#         search = request.GET.get('search')
#         if search:
#             products = products.filter(Q(name__icontains=search) | Q(description__icontains=search))
#         ordering = request.GET.get('ordering')
#         if ordering:
#             products = products.order_by(ordering)
#         serializer = TrainingCenterSerializer(products, many=True)
#         return Response(serializer.data)
#
#     def post(self,request):
#         serializer = TrainingCenterSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({'status': status.HTTP_201_CREATED, 'data': serializer.data})
#         return Response({'status': status.HTTP_400_BAD_REQUEST, 'errors': serializer.errors})
#
# class TrainingCentersApiView(APIView):
#     def get(self, request,pk):
#         country = TrainingCenter.objects.get(id=pk)
#         serializer = TrainingCenterSerializer(country)
#         return Response({'data':serializer.data, 'status':status.HTTP_200_OK})
#
#     def put(self, request, pk):
#         center = get_object_or_404(TrainingCenter, pk=pk)
#         serializer = TrainingCenterSerializer(center, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({'status': status.HTTP_200_OK, 'data': serializer.data})
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def patch(self, request, pk):
#         center = get_object_or_404(TrainingCenter, pk=pk)
#         serializer = TrainingCenterSerializer(center, data=request.data, partial=True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({'status': status.HTTP_200_OK, 'data': serializer.data})
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def delete(self, request, pk):
#         country = TrainingCenter.objects.get(id=pk)
#         country.delete()
#         return Response({'status': status.HTTP_200_OK})



