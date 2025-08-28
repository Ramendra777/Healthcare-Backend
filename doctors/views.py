from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django.shortcuts import get_object_or_404
from .models import Doctor
from .serializers import DoctorSerializer, DoctorListSerializer

class DoctorPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 50

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_doctor(request):
    """Create a new doctor"""
    try:
        serializer = DoctorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response({
                'message': 'Doctor created successfully',
                'doctor': serializer.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            'error': 'Doctor creation failed',
            'details': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_doctors(request):
    """Get all doctors"""
    try:
        doctors = Doctor.objects.all()
        specialization = request.GET.get('specialization')
        
        if specialization:
            doctors = doctors.filter(specialization__icontains=specialization)
        
        paginator = DoctorPagination()
        page = paginator.paginate_queryset(doctors, request)
        
        if page is not None:
            serializer = DoctorListSerializer(page, many=True)
            return paginator.get_paginated_response({
                'message': 'Doctors retrieved successfully',
                'doctors': serializer.data
            })
        
        serializer = DoctorListSerializer(doctors, many=True)
        return Response({
            'message': 'Doctors retrieved successfully',
            'doctors': serializer.data,
            'count': len(serializer.data)
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_doctor(request, doctor_id):
    """Get details of a specific doctor"""
    try:
        doctor = get_object_or_404(Doctor, id=doctor_id)
        serializer = DoctorSerializer(doctor)
        
        return Response({
            'message': 'Doctor retrieved successfully',
            'doctor': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_doctor(request, doctor_id):
    """Update doctor details"""
    try:
        doctor = get_object_or_404(Doctor, id=doctor_id, created_by=request.user)
        serializer = DoctorSerializer(doctor, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Doctor updated successfully',
                'doctor': serializer.data
            }, status=status.HTTP_200_OK)
        
        return Response({
            'error': 'Doctor update failed',
            'details': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_doctor(request, doctor_id):
    """Delete a doctor record"""
    try:
        doctor = get_object_or_404(Doctor, id=doctor_id, created_by=request.user)
        doctor_name = doctor.name
        doctor.delete()
        
        return Response({
            'message': f'Doctor "{doctor_name}" deleted successfully'
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)