from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django.shortcuts import get_object_or_404
from .models import Patient
from .serializers import PatientSerializer, PatientListSerializer

class PatientPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 50

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_patient(request):
    """Create a new patient"""
    try:
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response({
                'message': 'Patient created successfully',
                'patient': serializer.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            'error': 'Patient creation failed',
            'details': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_patients(request):
    """Get all patients created by the authenticated user"""
    try:
        patients = Patient.objects.filter(created_by=request.user)
        paginator = PatientPagination()
        page = paginator.paginate_queryset(patients, request)
        
        if page is not None:
            serializer = PatientListSerializer(page, many=True)
            return paginator.get_paginated_response({
                'message': 'Patients retrieved successfully',
                'patients': serializer.data
            })
        
        serializer = PatientListSerializer(patients, many=True)
        return Response({
            'message': 'Patients retrieved successfully',
            'patients': serializer.data,
            'count': len(serializer.data)
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_patient(request, patient_id):
    """Get details of a specific patient"""
    try:
        patient = get_object_or_404(Patient, id=patient_id, created_by=request.user)
        serializer = PatientSerializer(patient)
        
        return Response({
            'message': 'Patient retrieved successfully',
            'patient': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_patient(request, patient_id):
    """Update patient details"""
    try:
        patient = get_object_or_404(Patient, id=patient_id, created_by=request.user)
        serializer = PatientSerializer(patient, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Patient updated successfully',
                'patient': serializer.data
            }, status=status.HTTP_200_OK)
        
        return Response({
            'error': 'Patient update failed',
            'details': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_patient(request, patient_id):
    """Delete a patient record"""
    try:
        patient = get_object_or_404(Patient, id=patient_id, created_by=request.user)
        patient_name = patient.name
        patient.delete()
        
        return Response({
            'message': f'Patient "{patient_name}" deleted successfully'
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)