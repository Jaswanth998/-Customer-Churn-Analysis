# ==========================================
# PROJECT : CUSTOMER CHURN ANALYSIS
# STEP 1: LOAD DATASET
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("../Dataset/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Display basic information
print("\n========== DATASET LOADED SUCCESSFULLY ==========")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()



# ==========================================
# STEP 2: DATA QUALITY CHECKS
# ==========================================

print("\n========== DATA QUALITY CHECKS ==========")

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Check dataset data types
print("\nData Types:")
print(df.dtypes)

# Check unique values in each column
print("\nUnique Values:")
print(df.nunique())

print("\n========== QUALITY CHECKS COMPLETED ==========")




# ==========================================
# STEP 3: DESCRIPTIVE STATISTICS
# ==========================================

print("\n========== DESCRIPTIVE STATISTICS ==========")

# Numerical column statistics
print("\nNumerical Summary:")
print(df.describe())

# Categorical column statistics
print("\nCategorical Summary:")
print(df.describe(include="object"))

# Dataset dimensions
print("\nTotal Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("\n========== EDA COMPLETED ==========")




# ==========================================
# STEP 4: CUSTOMER CHURN DISTRIBUTION
# ==========================================

print("\n========== CUSTOMER CHURN DISTRIBUTION ==========")

# Customer count
print("\nChurn Count:")
print(df["Churn"].value_counts())

# Churn percentage
print("\nChurn Percentage:")
print((df["Churn"].value_counts(normalize=True) * 100).round(2))

# Visualize churn distribution
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Churn")
plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.show()





# ==========================================
# STEP 5: CHURN BY GENDER
# ==========================================

print("\n========== CHURN BY GENDER ==========")

# Customer count by gender and churn
print("\nGender-wise Churn Count:")
print(pd.crosstab(df["gender"], df["Churn"]))

# Churn rate by gender
gender_churn = pd.crosstab(
    df["gender"],
    df["Churn"],
    normalize="index"
) * 100

print("\nGender-wise Churn Percentage:")
print(gender_churn.round(2))

# Visualization
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="gender", hue="Churn")
plt.title("Customer Churn by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.show()



# ==========================================
# STEP 6: CHURN BY CONTRACT TYPE
# ==========================================

print("\n========== CHURN BY CONTRACT TYPE ==========")

# Contract-wise churn count
print("\nContract-wise Churn Count:")
print(pd.crosstab(df["Contract"], df["Churn"]))

# Contract-wise churn rate
contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"],
    normalize="index"
) * 100

print("\nContract-wise Churn Percentage:")
print(contract_churn.round(2))

# Visualization
plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="Contract",
    hue="Churn"
)

plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.show()



# ==========================================
# STEP 7: CHURN BY INTERNET SERVICE
# ==========================================

print("\n========== CHURN BY INTERNET SERVICE ==========")

# Internet service churn count
print("\nInternet Service Churn Count:")
print(pd.crosstab(df["InternetService"], df["Churn"]))

# Internet service churn rate
internet_churn = pd.crosstab(
    df["InternetService"],
    df["Churn"],
    normalize="index"
) * 100

print("\nInternet Service Churn Rate:")
print(internet_churn.round(2))

# Visualization
plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="InternetService",
    hue="Churn"
)

plt.title("Customer Churn by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.show()



# ==========================================
# STEP 8: CHURN BY TENURE GROUP
# ==========================================

print("\n========== CHURN BY TENURE GROUP ==========")

# Create tenure groups
df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[0, 12, 24, 48, 60, 72],
    labels=["0-12 Months", "13-24 Months",
            "25-48 Months", "49-60 Months", "61-72 Months"],
    include_lowest=True
)

# Churn count
print("\nTenure-wise Churn Count:")
print(pd.crosstab(df["TenureGroup"], df["Churn"]))

# Churn percentage
tenure_churn = pd.crosstab(
    df["TenureGroup"],
    df["Churn"],
    normalize="index"
) * 100

print("\nTenure-wise Churn Percentage:")
print(tenure_churn.round(2))

# Visualization
plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="TenureGroup",
    hue="Churn"
)

plt.title("Customer Churn by Tenure Group")
plt.xlabel("Customer Tenure")
plt.ylabel("Number of Customers")
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()




# ==========================================
# STEP 9: CHURN BY MONTHLY CHARGES
# ==========================================

print("\n========== CHURN BY MONTHLY CHARGES ==========")

# Average monthly charges by churn status
print("\nAverage Monthly Charges:")
print(df.groupby("Churn")["MonthlyCharges"].mean().round(2))

# Monthly charges distribution
plt.figure(figsize=(9, 5))

sns.boxplot(
    data=df,
    x="Churn",
    y="MonthlyCharges"
)

plt.title("Monthly Charges vs Customer Churn")
plt.xlabel("Customer Churn")
plt.ylabel("Monthly Charges")
plt.tight_layout()
plt.show()

# Monthly charges distribution by churn
plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="MonthlyCharges",
    hue="Churn",
    kde=True,
    bins=30
)

plt.title("Monthly Charges Distribution by Churn")
plt.xlabel("Monthly Charges")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.show()



# ==========================================
# STEP 11: CHURN BY PAYMENT METHOD
# ==========================================

print("\n========== CHURN BY PAYMENT METHOD ==========")

# Churn count
print("\nPayment Method Churn Count:")
print(pd.crosstab(df["PaymentMethod"], df["Churn"]))

# Churn percentage
payment_churn = pd.crosstab(
    df["PaymentMethod"],
    df["Churn"],
    normalize="index"
) * 100

print("\nPayment Method Churn Percentage:")
print(payment_churn.round(2))

# Visualization
plt.figure(figsize=(12, 6))

sns.countplot(
    data=df,
    x="PaymentMethod",
    hue="Churn"
)

plt.title("Customer Churn by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Number of Customers")
plt.xticks(rotation=20)
plt.tight_layout()

# AUTOMATIC SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Payment_Method.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()



# ==========================================
# STEP 12: CHURN BY TECH SUPPORT
# ==========================================

print("\n========== CHURN BY TECH SUPPORT ==========")

# Churn count
print("\nTech Support Churn Count:")
print(pd.crosstab(df["TechSupport"], df["Churn"]))

# Churn percentage
tech_churn = pd.crosstab(
    df["TechSupport"],
    df["Churn"],
    normalize="index"
) * 100

print("\nTech Support Churn Percentage:")
print(tech_churn.round(2))

# Visualization
plt.figure(figsize=(10, 6))

sns.countplot(
    data=df,
    x="TechSupport",
    hue="Churn"
)

plt.title("Customer Churn by Tech Support")
plt.xlabel("Tech Support")
plt.ylabel("Number of Customers")
plt.tight_layout()

# AUTOMATIC SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Tech_Support.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()




# ==========================================
# STEP 13: CHURN BY ONLINE SECURITY
# ==========================================

print("\n========== CHURN BY ONLINE SECURITY ==========")

# Churn count
print("\nOnline Security Churn Count:")
print(pd.crosstab(df["OnlineSecurity"], df["Churn"]))

# Churn percentage
security_churn = pd.crosstab(
    df["OnlineSecurity"],
    df["Churn"],
    normalize="index"
) * 100

print("\nOnline Security Churn Percentage:")
print(security_churn.round(2))

# Visualization
plt.figure(figsize=(10, 6))

sns.countplot(
    data=df,
    x="OnlineSecurity",
    hue="Churn"
)

plt.title("Customer Churn by Online Security")
plt.xlabel("Online Security")
plt.ylabel("Number of Customers")
plt.tight_layout()

# AUTOMATIC IMAGE SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Online_Security.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()




# ==========================================
# STEP 14: CHURN BY SENIOR CITIZEN
# ==========================================

print("\n========== CHURN BY SENIOR CITIZEN ==========")

# Churn count
print("\nSenior Citizen Churn Count:")
print(pd.crosstab(df["SeniorCitizen"], df["Churn"]))

# Churn percentage
senior_churn = pd.crosstab(
    df["SeniorCitizen"],
    df["Churn"],
    normalize="index"
) * 100

print("\nSenior Citizen Churn Percentage:")
print(senior_churn.round(2))

# Visualization
plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="SeniorCitizen",
    hue="Churn"
)

plt.title("Customer Churn by Senior Citizen Status")
plt.xlabel("Senior Citizen (0 = No, 1 = Yes)")
plt.ylabel("Number of Customers")
plt.xticks([0, 1], ["Non-Senior Citizen", "Senior Citizen"])
plt.tight_layout()

# AUTOMATIC IMAGE SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Senior_Citizen.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ==========================================
# STEP 15: CHURN BY PARTNER STATUS
# ==========================================

print("\n========== CHURN BY PARTNER STATUS ==========")

# Churn count
print("\nPartner Status Churn Count:")
print(pd.crosstab(df["Partner"], df["Churn"]))

# Churn percentage
partner_churn = pd.crosstab(
    df["Partner"],
    df["Churn"],
    normalize="index"
) * 100

print("\nPartner Status Churn Percentage:")
print(partner_churn.round(2))

# Visualization
plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="Partner",
    hue="Churn"
)

plt.title("Customer Churn by Partner Status")
plt.xlabel("Has Partner")
plt.ylabel("Number of Customers")
plt.tight_layout()

# AUTOMATIC IMAGE SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Partner_Status.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()




# ==========================================
# STEP 16: CHURN BY DEPENDENTS
# ==========================================

print("\n========== CHURN BY DEPENDENTS ==========")

# Churn count
print("\nDependents Churn Count:")
print(pd.crosstab(df["Dependents"], df["Churn"]))

# Churn percentage
dependents_churn = pd.crosstab(
    df["Dependents"],
    df["Churn"],
    normalize="index"
) * 100

print("\nDependents Churn Percentage:")
print(dependents_churn.round(2))

# Visualization
plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="Dependents",
    hue="Churn"
)

plt.title("Customer Churn by Dependents")
plt.xlabel("Has Dependents")
plt.ylabel("Number of Customers")
plt.tight_layout()

# AUTOMATIC IMAGE SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Dependents.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()




# ==========================================
# STEP 17: CHURN BY PAPERLESS BILLING
# ==========================================

print("\n========== CHURN BY PAPERLESS BILLING ==========")

# Churn count
print("\nPaperless Billing Churn Count:")
print(pd.crosstab(df["PaperlessBilling"], df["Churn"]))

# Churn percentage
paperless_churn = pd.crosstab(
    df["PaperlessBilling"],
    df["Churn"],
    normalize="index"
) * 100

print("\nPaperless Billing Churn Percentage:")
print(paperless_churn.round(2))

# Visualization
plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="PaperlessBilling",
    hue="Churn"
)

plt.title("Customer Churn by Paperless Billing")
plt.xlabel("Paperless Billing")
plt.ylabel("Number of Customers")
plt.tight_layout()

# AUTOMATIC IMAGE SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Paperless_Billing.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()





# ==========================================
# STEP 18: CHURN BY PHONE SERVICE
# ==========================================

print("\n========== CHURN BY PHONE SERVICE ==========")

# Churn count
print("\nPhone Service Churn Count:")
print(pd.crosstab(df["PhoneService"], df["Churn"]))

# Churn percentage
phone_churn = pd.crosstab(
    df["PhoneService"],
    df["Churn"],
    normalize="index"
) * 100

print("\nPhone Service Churn Percentage:")
print(phone_churn.round(2))

# Visualization
plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="PhoneService",
    hue="Churn"
)

plt.title("Customer Churn by Phone Service")
plt.xlabel("Phone Service")
plt.ylabel("Number of Customers")
plt.tight_layout()

# AUTOMATIC IMAGE SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Phone_Service.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()




# ==========================================
# STEP 19: CHURN BY MULTIPLE LINES
# ==========================================

print("\n========== CHURN BY MULTIPLE LINES ==========")

# Churn count
print("\nMultiple Lines Churn Count:")
print(pd.crosstab(df["MultipleLines"], df["Churn"]))

# Churn percentage
multiple_lines_churn = pd.crosstab(
    df["MultipleLines"],
    df["Churn"],
    normalize="index"
) * 100

print("\nMultiple Lines Churn Percentage:")
print(multiple_lines_churn.round(2))

# Visualization
plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="MultipleLines",
    hue="Churn"
)

plt.title("Customer Churn by Multiple Lines")
plt.xlabel("Multiple Lines")
plt.ylabel("Number of Customers")
plt.tight_layout()

# AUTOMATIC IMAGE SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Multiple_Lines.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()




# ==========================================
# STEP 20: CHURN BY ONLINE BACKUP
# ==========================================

print("\n========== CHURN BY ONLINE BACKUP ==========")

# Churn count
print("\nOnline Backup Churn Count:")
print(pd.crosstab(df["OnlineBackup"], df["Churn"]))

# Churn percentage
backup_churn = pd.crosstab(
    df["OnlineBackup"],
    df["Churn"],
    normalize="index"
) * 100

print("\nOnline Backup Churn Percentage:")
print(backup_churn.round(2))

# Visualization
plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="OnlineBackup",
    hue="Churn"
)

plt.title("Customer Churn by Online Backup")
plt.xlabel("Online Backup")
plt.ylabel("Number of Customers")
plt.tight_layout()

# AUTOMATIC IMAGE SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Online_Backup.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()





# ==========================================
# STEP 21: CHURN BY DEVICE PROTECTION
# ==========================================

print("\n========== CHURN BY DEVICE PROTECTION ==========")

# Churn count
print("\nDevice Protection Churn Count:")
print(pd.crosstab(df["DeviceProtection"], df["Churn"]))

# Churn percentage
device_churn = pd.crosstab(
    df["DeviceProtection"],
    df["Churn"],
    normalize="index"
) * 100

print("\nDevice Protection Churn Percentage:")
print(device_churn.round(2))

# Visualization
plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="DeviceProtection",
    hue="Churn"
)

plt.title("Customer Churn by Device Protection")
plt.xlabel("Device Protection")
plt.ylabel("Number of Customers")
plt.tight_layout()

# AUTOMATIC IMAGE SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Device_Protection.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()





# ==========================================
# STEP 22: CHURN BY STREAMING TV
# ==========================================

print("\n========== CHURN BY STREAMING TV ==========")

# Churn count
print("\nStreaming TV Churn Count:")
print(pd.crosstab(df["StreamingTV"], df["Churn"]))

# Churn percentage
streaming_tv_churn = pd.crosstab(
    df["StreamingTV"],
    df["Churn"],
    normalize="index"
) * 100

print("\nStreaming TV Churn Percentage:")
print(streaming_tv_churn.round(2))

# Visualization
plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="StreamingTV",
    hue="Churn"
)

plt.title("Customer Churn by Streaming TV")
plt.xlabel("Streaming TV")
plt.ylabel("Number of Customers")
plt.tight_layout()

# AUTOMATIC IMAGE SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Streaming_TV.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()





# ==========================================
# STEP 23: CHURN BY STREAMING MOVIES
# ==========================================

print("\n========== CHURN BY STREAMING MOVIES ==========")

# Churn count
print("\nStreaming Movies Churn Count:")
print(pd.crosstab(df["StreamingMovies"], df["Churn"]))

# Churn percentage
streaming_movies_churn = pd.crosstab(
    df["StreamingMovies"],
    df["Churn"],
    normalize="index"
) * 100

print("\nStreaming Movies Churn Percentage:")
print(streaming_movies_churn.round(2))

# Visualization
plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="StreamingMovies",
    hue="Churn"
)

plt.title("Customer Churn by Streaming Movies")
plt.xlabel("Streaming Movies")
plt.ylabel("Number of Customers")
plt.tight_layout()

# AUTOMATIC IMAGE SAVE
plt.savefig(
    "../Visualizations/Customer_Churn_by_Streaming_Movies.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()





# ==========================================
# STEP 24: DATA CLEANING
# ==========================================

print("\n========== DATA CLEANING ==========")

# Check dataset shape
print("\nOriginal Dataset Shape:")
print(df.shape)

# Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Remove unnecessary spaces
df.columns = df.columns.str.strip()

# Clean TotalCharges
df["TotalCharges"] = df["TotalCharges"].astype(str).str.strip()

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# Check missing values after conversion
print("\nMissing Values After Conversion:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Remove duplicate records if any
df = df.drop_duplicates()

# Final dataset information
print("\nCleaned Dataset Shape:")
print(df.shape)

print("\nCleaned Dataset Information:")
print(df.info())



# ==========================================
# STEP 25: HANDLE MISSING VALUES
# ==========================================

print("\n========== HANDLING MISSING VALUES ==========")

# Check missing TotalCharges records
missing_records = df[df["TotalCharges"].isnull()]

print("\nMissing TotalCharges Records:")
print(missing_records[["customerID", "tenure", "TotalCharges"]])

# Fill missing TotalCharges with 0
df["TotalCharges"] = df["TotalCharges"].fillna(0)

# Verify missing values
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Final validation
print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

print("\nFinal Dataset Shape:")
print(df.shape)




# ==========================================
# STEP 26: SAVE CLEANED DATASET
# ==========================================

print("\n========== SAVING CLEANED DATASET ==========")

# Save cleaned dataset
df.to_csv(
    "../Dataset/Customer_Churn_Cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully!")

# Verify saved dataset
cleaned_df = pd.read_csv(
    "../Dataset/Customer_Churn_Cleaned.csv"
)

print("\nFinal Dataset Shape:")
print(cleaned_df.shape)

print("\nFinal Dataset Columns:")
print(cleaned_df.columns.tolist())

print("\nFinal Missing Values:")
print(cleaned_df.isnull().sum().sum())

print("\nDataset is ready for SQL and Power BI!")

