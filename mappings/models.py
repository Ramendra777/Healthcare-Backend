from django.db import models
from django.contrib.auth import get_user_model
from patients.models import Patient
from doctors.models import Doctor

User = get_user_model()

class PatientDoctorMapping(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='doctor_mappings')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='patient_mappings')
    assigned_date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)
    is_primary = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mappings')
    
    class Meta:
        unique_together = ('patient', 'doctor')
        ordering = ['-assigned_date']
    
    def __str__(self):
        return f"{self.patient.name} -> Dr. {self.doctor.name}"
    
    def save(self, *args, **kwargs):
        # If this is set as primary, ensure no other mapping for this patient is primary
        if self.is_primary:
            PatientDoctorMapping.objects.filter(
                patient=self.patient
            ).exclude(id=self.id).update(is_primary=False)
        super().save(*args, **kwargs)