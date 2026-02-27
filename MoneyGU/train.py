import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier

# 1. โหลดข้อมูล
df = pd.read_csv('train_u6lujuX_CVtuZ9i.csv')

# 2. จัดการ Missing Values (เติมค่าว่าง)
df['Gender'].fillna(df['Gender'].mode()[0], inplace=True)
df['Married'].fillna(df['Married'].mode()[0], inplace=True)
df['Dependents'].fillna(df['Dependents'].mode()[0], inplace=True)
df['Self_Employed'].fillna(df['Self_Employed'].mode()[0], inplace=True)
df['LoanAmount'].fillna(df['LoanAmount'].median(), inplace=True)
df['Loan_Amount_Term'].fillna(df['Loan_Amount_Term'].mode()[0], inplace=True)
df['Credit_History'].fillna(df['Credit_History'].mode()[0], inplace=True)

# 3. ลบ Column ที่ไม่จำเป็น
df = df.drop('Loan_ID', axis=1)

# 4. แปลงข้อมูล Categorical เป็น Numerical (Label Encoding)
label_encoders = {}
categorical_columns = ['Gender', 'Married', 'Dependents', 'Education', 'Self_Employed', 'Property_Area', 'Loan_Status']

for col in categorical_columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

# 5. แยก Feature (X) และ Target (y)
X = df.drop('Loan_Status', axis=1)
y = df['Loan_Status']

# 6. เทรนโมเดล
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 7. บันทึกโมเดลและ Label Encoders เพื่อเอาไปใช้ใน Django
joblib.dump(model, 'loan_model.pkl')
joblib.dump(label_encoders, 'label_encoders.pkl')
print("Model and Encoders saved successfully!")