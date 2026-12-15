from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("loans", "0001_initial")]
    operations = [
        migrations.AddField(
            model_name="loanapplication",
            name="total_payable",
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True),
        ),
        migrations.AddField(
            model_name="loanapplication",
            name="applicant_signature",
            field=models.ImageField(blank=True, upload_to="signatures/"),
        ),
        migrations.AddField(
            model_name="loanapplication",
            name="guarantor_signature",
            field=models.ImageField(blank=True, upload_to="signatures/"),
        ),
        migrations.AddField(
            model_name="loanapplication",
            name="guarantor_undertaking_signature",
            field=models.ImageField(blank=True, upload_to="signatures/"),
        ),
        migrations.AddField(
            model_name="loanapplication",
            name="consent_signature",
            field=models.ImageField(blank=True, upload_to="signatures/"),
        ),
    ]
