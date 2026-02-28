from django.db import models



class LoanApplication(models.Model):
    # 1. ฟิลด์ข้อมูลที่รับมาจากผู้ใช้ (ตาม Features ที่ใช้เทรน ML)
    fullname = models.CharField(max_length=100, null=True, blank=True)
    phone_number = models.CharField(max_length=20, null=True, blank=True)
    gender = models.CharField(max_length=10, null=True, blank=True)
    married = models.CharField(max_length=5, null=True, blank=True)
    dependents = models.CharField(max_length=10, null=True, blank=True)
    education = models.CharField(max_length=20, null=True, blank=True)
    self_employed = models.CharField(max_length=5, null=True, blank=True)
    applicant_income = models.IntegerField(default=0)
    coapplicant_income = models.FloatField(default=0.0)
    loan_amount = models.FloatField(default=0.0)
    loan_amount_term = models.FloatField(default=360.0)
    credit_history = models.FloatField(default=1.0)
    property_area = models.CharField(max_length=20, null=True, blank=True)

    # 2. ฟิลด์สำหรับเก็บผลลัพธ์ (สำคัญมากสำหรับการทำ Retrain โมเดล)
    predicted_status = models.CharField(max_length=5, null=True, blank=True) # ผลที่ AI ทำนายออกมา (Y หรือ N)
    actual_status = models.CharField(max_length=5, null=True, blank=True)    # ผลการอนุมัติจริง (แอดมินมาอัปเดตทีหลัง ใช้เป็นเป้าหมาย/Label ตอนเทรนใหม่)
    
    # 3. ฟิลด์เก็บเวลาที่กรอกข้อมูล
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Application {self.id} - Predicted: {self.predicted_status} | Actual: {self.actual_status}"