from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django.shortcuts import get_object_or_404
from .models import PatientDoctorMapping
from .serializers import (
    PatientDoctorMappingSerializer, 
    PatientDoctorMappingDetailSerializer,
    PatientMappingsSerializer
)
from patients.models import Patient
from doctors.models import Doctor

class MappingPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 50

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_mapping(request):
    """Assign a doctor to a patient"""
    try:
        serializer = PatientDoctorMappingSerializer(data=request.data)
        if serializer.is_valid():
            # Verify that the patient belongs to the authenticated user
            patient = serializer.validated_data['patient']
            if patient.created_by != request.user:
                return Response({
                    'error': 'Permission denied',
                    'message': 'You can only assign doctors to your own patients'
                }, status=status.HTTP_403_FORBIDDEN)
            
            serializer.save(created_by=request.user)
            return Response({
                'message': 'Doctor assigned to patient successfully',
                'mapping': serializer.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            'error': 'Mapping creation failed',
            'details': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_mappings(request):
    """Get all patient-doctor mappings"""
    try:
        mappings = PatientDoctorMapping.objects.filter(created_by=request.user)
        paginator = MappingPagination()
        page = paginator.paginate_queryset(mappings, request)
        
        if page is not None:
            serializer = PatientDoctorMappingDetailSerializer(page, many=True)
            return paginator.get_paginated_response({
                'message': 'Mappings retrieved successfully',
                'mappings': serializer.data
            })
        
        serializer = PatientDoctorMappingDetailSerializer(mappings, many=True)
        return Response({
            'message': 'Mappings retrieved successfully',
            'mappings': serializer.data,
            'count': len(serializer.data)
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_patient_mappings(request, patient_id):
    """Get all doctors assigned to a specific patient"""
    try:
        patient = get_object_or_404(Patient, id=patient_id, created_by=request.user)
        mappings = PatientDoctorMapping.objects.filter(patient=patient)
        serializer = PatientMappingsSerializer(mappings, many=True)
        
        return Response({
            'message': f'Doctors assigned to {patient.name} retrieved successfully',
            'patient': {
                'id': patient.id,
                'name': patient.name,
                'email': patient.email
            },
            'mappings': serializer.data,
            'count': len(serializer.data)
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_mapping(request, mapping_id):
    """Update a patient-doctor mapping"""
    try:
        mapping = get_object_or_404(PatientDoctorMapping, id=mapping_id, created_by=request.user)
        serializer = PatientDoctorMappingSerializer(mapping, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Mapping updated successfully',
                'mapping': serializer.data
            }, status=status.HTTP_200_OK)
        
        return Response({
            'error': 'Mapping update failed',
            'details': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_mapping(request, mapping_id):
    """Remove a doctor from a patient"""
    try:
        mapping = get_object_or_404(PatientDoctorMapping, id=mapping_id, created_by=request.user)
        patient_name = mapping.patient.name
        doctor_name = mapping.doctor.name
        mapping.delete()
        
        return Response({
            'message': f'Dr. {doctor_name} removed from patient {patient_name} successfully'
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'error': 'Internal server error',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)