from rest_framework import serializers
from .models import PatientDoctorMapping
from patients.serializers import PatientListSerializer
from doctors.serializers import DoctorListSerializer

class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)
    doctor_specialization = serializers.CharField(source='doctor.specialization', read_only=True)
    created_by_name = serializers.CharField(source='created_by.name', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient', 'doctor', 'patient_name', 'doctor_name', 
            'doctor_specialization', 'assigned_date', 'notes', 'is_primary',
            'created_by', 'created_by_name'
        ]
        read_only_fields = ('id', 'assigned_date', 'created_by')
    
    def validate(self, attrs):
        patient = attrs.get('patient')
        doctor = attrs.get('doctor')
        
        # Check if mapping already exists (for creation only)
        if not self.instance:
            if PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
                raise serializers.ValidationError("This patient is already assigned to this doctor.")
        
        return attrs

class PatientDoctorMappingDetailSerializer(serializers.ModelSerializer):
    patient = PatientListSerializer(read_only=True)
    doctor = DoctorListSerializer(read_only=True)
    created_by_name = serializers.CharField(source='created_by.name', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient', 'doctor', 'assigned_date', 'notes', 
            'is_primary', 'created_by', 'created_by_name'
        ]
        read_only_fields = ('id', 'assigned_date', 'created_by')

class PatientMappingsSerializer(serializers.ModelSerializer):
    doctor = DoctorListSerializer(read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = ['id', 'doctor', 'assigned_date', 'notes', 'is_primary']