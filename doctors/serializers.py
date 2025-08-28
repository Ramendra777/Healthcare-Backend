from rest_framework import serializers
from .models import Doctor

class DoctorSerializer(serializers.ModelSerializer):
    created_by_name = serializers.CharField(source='created_by.name', read_only=True)
    
    class Meta:
        model = Doctor
        fields = [
            'id', 'name', 'email', 'phone', 'specialization', 'qualification',
            'experience_years', 'gender', 'address', 'consultation_fee',
            'availability', 'bio', 'created_by', 'created_by_name', 
            'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_by', 'created_at', 'updated_at')
    
    def validate_email(self, value):
        if Doctor.objects.filter(email=value).exclude(id=getattr(self.instance, 'id', None)).exists():
            raise serializers.ValidationError("A doctor with this email already exists.")
        return value
    
    def validate_phone(self, value):
        if not value.isdigit() or len(value) < 10:
            raise serializers.ValidationError("Phone number must be at least 10 digits.")
        return value
    
    def validate_experience_years(self, value):
        if value < 0:
            raise serializers.ValidationError("Experience years cannot be negative.")
        if value > 60:
            raise serializers.ValidationError("Experience years seems unrealistic.")
        return value
    
    def validate_consultation_fee(self, value):
        if value < 0:
            raise serializers.ValidationError("Consultation fee cannot be negative.")
        return value

class DoctorListSerializer(serializers.ModelSerializer):
    created_by_name = serializers.CharField(source='created_by.name', read_only=True)
    
    class Meta:
        model = Doctor
        fields = [
            'id', 'name', 'email', 'phone', 'specialization', 
            'experience_years', 'consultation_fee', 'created_by_name', 'created_at'
        ]