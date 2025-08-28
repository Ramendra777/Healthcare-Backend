from rest_framework import serializers
from .models import Patient

class PatientSerializer(serializers.ModelSerializer):
    created_by_name = serializers.CharField(source='created_by.name', read_only=True)
    age = serializers.SerializerMethodField()
    
    class Meta:
        model = Patient
        fields = [
            'id', 'name', 'email', 'phone', 'date_of_birth', 'gender',
            'address', 'emergency_contact', 'emergency_phone', 'medical_history',
            'allergies', 'created_by', 'created_by_name', 'created_at', 
            'updated_at', 'age'
        ]
        read_only_fields = ('id', 'created_by', 'created_at', 'updated_at')
    
    def get_age(self, obj):
        from datetime import date
        today = date.today()
        return today.year - obj.date_of_birth.year - ((today.month, today.day) < (obj.date_of_birth.month, obj.date_of_birth.day))
    
    def validate_email(self, value):
        if Patient.objects.filter(email=value).exclude(id=getattr(self.instance, 'id', None)).exists():
            raise serializers.ValidationError("A patient with this email already exists.")
        return value
    
    def validate_phone(self, value):
        if not value.isdigit() or len(value) < 10:
            raise serializers.ValidationError("Phone number must be at least 10 digits.")
        return value

class PatientListSerializer(serializers.ModelSerializer):
    created_by_name = serializers.CharField(source='created_by.name', read_only=True)
    age = serializers.SerializerMethodField()
    
    class Meta:
        model = Patient
        fields = ['id', 'name', 'email', 'phone', 'gender', 'created_by_name', 'created_at', 'age']
    
    def get_age(self, obj):
        from datetime import date
        today = date.today()
        return today.year - obj.date_of_birth.year - ((today.month, today.day) < (obj.date_of_birth.month, obj.date_of_birth.day))