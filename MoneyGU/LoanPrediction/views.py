from django.shortcuts import render,redirect
import joblib
import pandas as pd
import os
from django.conf import settings
from .models import LoanApplication 
from django.contrib import messages


# โหลดโมเดลเมื่อเริ่มเซิร์ฟเวอร์ (ระบุ Path ให้ตรงกับที่คุณวางไฟล์ไว้)
MODEL_PATH = os.path.join(settings.BASE_DIR, 'LoanPrediction', 'loan_model.pkl')
ENCODER_PATH = os.path.join(settings.BASE_DIR, 'LoanPrediction', 'label_encoders.pkl')

model = joblib.load(MODEL_PATH)
label_encoders = joblib.load(ENCODER_PATH)

def predict_loan(request):
    if request.method == 'POST':
        # 1. รับค่าจากฟอร์ม HTML (ชื่อ key ต้องตรงกับ attribute 'name' ใน <input> หรือ <select> ของ HTML)
        data = {
            'Gender': request.POST.get('Gender'),
            'Married': request.POST.get('Married'),
            'Dependents': request.POST.get('Dependents'),
            'Education': request.POST.get('Education'),
            'Self_Employed': request.POST.get('Self_Employed'),
            'ApplicantIncome': int(request.POST.get('ApplicantIncome', 0)),
            'CoapplicantIncome': float(request.POST.get('CoapplicantIncome', 0.0)),
            'LoanAmount': float(request.POST.get('LoanAmount', 0.0)),
            'Loan_Amount_Term': float(request.POST.get('Loan_Amount_Term', 360.0)),
            'Credit_History': float(request.POST.get('Credit_History', 1.0)),
            'Property_Area': request.POST.get('Property_Area'),
        }
          
        # 2. สร้าง DataFrame
        df_input = pd.DataFrame([data])

        # 3. ทำ Label Encoding ให้ข้อมูลที่รับมา (ต้องแปลงให้เป็นตัวเลขเหมือนตอนเทรน)
        for col in ['Gender', 'Married', 'Dependents', 'Education', 'Self_Employed', 'Property_Area']:
            le = label_encoders[col]
            # เผื่อกรณีค่าที่รับมาไม่เคยมีในตอนเทรน ให้ handle ด้วย
            try:
                df_input[col] = le.transform(df_input[col])
            except ValueError:
                # ถ้าเจอค่าแปลกๆ ให้เซ็ตเป็นค่า default (เช่น index 0)
                df_input[col] = 0

        # 4. ทำนายผล
        prediction = model.predict(df_input)[0]
        
        # 5. แปลงผลลัพธ์กลับเป็นข้อความ (0 = N, 1 = Y)
        status_encoder = label_encoders['Loan_Status']
        result = status_encoder.inverse_transform([prediction])[0]
        
        if result == 'Y':
            message = "ยินดีด้วย! สินเชื่อของคุณมีโอกาสได้รับการอนุมัติ"
        else:
            message = "เสียใจด้วย สินเชื่อของคุณมีโอกาสไม่ผ่านการอนุมัติ"

        FullName = request.POST.get('FullName')
        PhoneNumber = request.POST.get('PhoneNumber')

        LoanApplication.objects.create(
            fullname=FullName,
            phone_number=PhoneNumber,
            gender=data['Gender'],
            married=data['Married'],
            dependents=data['Dependents'],
            education=data['Education'],
            self_employed=data['Self_Employed'],
            applicant_income=data['ApplicantIncome'],
            coapplicant_income=data['CoapplicantIncome'],
            loan_amount=data['LoanAmount'],
            loan_amount_term=data['Loan_Amount_Term'],
            credit_history=data['Credit_History'],
            property_area=data['Property_Area'],
            predicted_status=result # เซฟผลทำนายเก็บไว้ด้วย
        )

        # 6. ส่งผลลัพธ์กลับไปแสดงที่ HTML
        return render(request, 'doc.html', {'message': message})

    # ถ้าเป็น GET Request (เข้าหน้าเว็บปกติ) ให้แสดงหน้าฟอร์ม
    return render(request, 'form.html')


def index(request):
    return render(request, "index.html")


def form(request):
    return render(request, "form.html")

def doc(request):
    return render(request, "doc.html")


def verify(request):
    application = LoanApplication.objects.last()
    
    context = {
        'loan_amount': application.loan_amount,
        'income': application.applicant_income,
        'fullname': application.fullname,
        'predicted_status': application.predicted_status,
    }

    return render(request, 'verify.html', context)

## save ลง database
