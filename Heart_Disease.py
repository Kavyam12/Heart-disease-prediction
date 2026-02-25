import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, VotingClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_curve, auc
import warnings


warnings.filterwarnings('ignore')


sns.set_style("whitegrid")


try:
    df = pd.read_csv('/Users/kavyamkumar2004/Desktop/Applicative Project/heart.csv')
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("Error: heart.csv not found. Please make sure the file exists in the correct path.")
    exit()

print("\nFirst 5 rows:")
print(df.head())

print("\nLast 5 rows:")
print(df.tail())

print("\nData Info:")
df.info()

print("\nData Statistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())


duplicates = df.duplicated().sum()
if duplicates > 0:
    print(f"\nDropping {duplicates} duplicate rows...")
    df.drop_duplicates(inplace=True)
    print(f"New Shape: {df.shape}")
else:
    print("\nNo duplicates found.")



print("\nMean feature values grouped by Target (0 vs 1):")
print(df.groupby('target').mean())

print("\nChest Pain Type vs Heart Disease Frequency:")
cp_stat = pd.crosstab(df['cp'], df['target'])
print(cp_stat)




X = df.drop('target', axis=1)
y = df['target']


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("\nTrain-Test Split Completed")
print(f"X_train shape: {X_train.shape}")
print(f"X_test shape: {X_test.shape}")



scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("Feature Scaling Completed")




clf1 = LogisticRegression(random_state=42)
clf2 = RandomForestClassifier(n_estimators=100, random_state=42)
clf3 = GradientBoostingClassifier(random_state=42)

eclf = VotingClassifier(
    estimators=[('lr', clf1), ('rf', clf2), ('gb', clf3)],
    voting='soft'
)
print("\nTraining Voting Classifier...")
eclf.fit(X_train_scaled, y_train)
print("Training Complete.")


y_pred = eclf.predict(X_test_scaled)
acc = accuracy_score(y_test, y_pred)
print(f"\nVoting Classifier Accuracy: {acc*100:.2f}%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))


cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:")
print(cm)

cv_scores = cross_val_score(eclf, X_train_scaled, y_train, cv=5)
print(f"\nCross Validation Scores: {cv_scores}")
print(f"Mean CV Accuracy: {cv_scores.mean()*100:.2f}%")


print("\nIndividual Model Performance:")
models = {
    "Logistic Regression": clf1,
    "Random Forest": clf2,
    "Gradient Boosting": clf3
}

for name, model in models.items():
    model.fit(X_train_scaled, y_train)
    y_p = model.predict(X_test_scaled)
    a = accuracy_score(y_test, y_p)
    print(f"{name} Accuracy: {a*100:.2f}%")


rf_model = models["Random Forest"] 
importances = rf_model.feature_importances_
feature_names = X.columns
feature_importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importances
}).sort_values(by="Importance", ascending=False)

print("\nFeature Importance:")
print(feature_importance_df)


y_prob = eclf.predict_proba(X_test_scaled)[:, 1]
fpr, tpr, _ = roc_curve(y_test, y_prob)
roc_auc = auc(fpr, tpr)
print(f"\nROC AUC Score: {roc_auc:.2f}")



def get_user_input():
    print("\n" + "="*40)
    print("      HEART DISEASE PREDICTION SYSTEM      ")
    print("="*40)
    print("Please enter the following details:")

    try:
        age = float(input("Age: "))
        sex = float(input("Sex (1 = Male, 0 = Female): "))
        cp = float(input("Chest Pain Type (0-3): "))
        trestbps = float(input("Resting Blood Pressure (mm Hg): "))
        chol = float(input("Serum Cholesterol (mg/dl): "))
        fbs = float(input("Fasting Blood Sugar > 120 mg/dl (1 = True, 0 = False): "))
        restecg = float(input("Resting ECG Results (0-2): "))
        thalach = float(input("Maximum Heart Rate Achieved: "))
        exang = float(input("Chest pain during exercise (1 = Yes, 0 = No): "))
        oldpeak = float(input("Heart signal line on ECG after Exercise: "))
        slope = float(input("Heart Recovery Pattern after exercise (0-2): "))
        ca = float(input("Number of clear heart blood vessels in X-ray dye test: "))
        thal = float(input("Blood oxygen problem type (0 = Normal, 1 = Fixed Defect, 2 = Reversable Defect): "))
        
        user_data = pd.DataFrame([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]],
                                 columns=['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'])
        return user_data
    except ValueError:
        print("\nInvalid input! Please enter numeric values.")
        return None

def predict_heart_disease():
    while True:
        user_input = get_user_input()
        if user_input is not None:

            user_input_scaled = scaler.transform(user_input)
            

            prediction = eclf.predict(user_input_scaled)[0]
            probability = eclf.predict_proba(user_input_scaled)[0][1]
            
            print("\n" + "-"*30)
            print("       PREDICTION RESULT       ")
            print("-"*30)
            
            if prediction == 1:
                print(f"⚠️  Result: HIGH RISK of Heart Disease")
                print(f"📊 Probability: {probability*100:.2f}%")
                print("Please consult a healthcare professional.")
            else:
                print(f"✅  Result: LOW RISK of Heart Disease")
                print(f"📊 Probability: {probability*100:.2f}%")
                print("Maintain a healthy lifestyle!")
            print("-"*30)
            
        cont = input("\nDo you want to check another patient? (yes/no): ").lower()
        if cont != 'yes':
            print("\nExiting system. Stay healthy!")
            break


if __name__ == "__main__":
    predict_heart_disease()