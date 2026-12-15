from django.db import models


class LoanApplication(models.Model):
    STATUS = [("pending", "Pending"), ("approved", "Approved"), ("declined", "Declined")]

    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    loan_type = models.CharField(max_length=20, blank=True)
    amount_requested = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    total_payable = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS, default="pending")
    data = models.JSONField()  # every form field, labelled
    applicant_photo = models.ImageField(upload_to="photos/applicants/", blank=True)
    guarantor_photo = models.ImageField(upload_to="photos/guarantors/", blank=True)
    applicant_signature = models.ImageField(upload_to="signatures/", blank=True)
    guarantor_signature = models.ImageField(upload_to="signatures/", blank=True)
    guarantor_undertaking_signature = models.ImageField(upload_to="signatures/", blank=True)
    consent_signature = models.ImageField(upload_to="signatures/", blank=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

    @property
    def ref(self):
        return f"AJIF-{self.pk:05d}"

    def __str__(self):
        return f"{self.ref} {self.full_name}"
