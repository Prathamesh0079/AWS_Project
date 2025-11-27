# sales_prediction.py
import boto3
import pandas as pd
from io import StringIO
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# ---------- Read Cleaned Data from S3 ----------
bucket_name = 'my-first-bucket-290803'
file_key = 'sales_cleaned.csv'

s3 = boto3.client('s3')
obj = s3.get_object(Bucket=bucket_name, Key=file_key)
data = obj['Body'].read().decode('utf-8')
df = pd.read_csv(StringIO(data))

print("✅ Data loaded from S3!")
print(df.head())

# ---------- ML Model ----------
X = df[['quantity', 'subtotal']]
y = df['total_revenue']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\n📊 Model Performance:")
print(f"Mean Squared Error: {mse:.2f}")
print(f"R² Score: {r2:.2f}")

# ---------- Save and Upload Predictions ----------
df_pred = X_test.copy()
df_pred['actual'] = y_test
df_pred['predicted'] = y_pred

csv_buffer = StringIO()
df_pred.to_csv(csv_buffer, index=False)

s3.put_object(
    Bucket=bucket_name,
    Key='sales_predictions.csv',
    Body=csv_buffer.getvalue()
)

print("☁️ Predictions uploaded to S3 as 'processed/sales_predictions.csv'")