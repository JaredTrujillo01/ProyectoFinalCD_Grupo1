import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, roc_auc_score
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

print("ENTRENANDO MODELO OPTIMIZADO...")

df = pd.read_csv('Data_Grupo1.csv')

if 'mental_state' in df.columns:
    df['high_risk'] = df['mental_state'].apply(lambda x: 1 if isinstance(x, str) and 'stress' in x.lower() else 0)
elif all(col in df.columns for col in ['anxiety_level', 'stress_level']):
    df['high_risk'] = ((df['anxiety_level'] >= 7) | (df['stress_level'] >= 7)).astype(int)
else:
    df['high_risk'] = 0

features_to_use = [
    'age', 'anxiety_level', 'stress_level', 'mood_level',
    'daily_screen_time_min', 'social_media_time_min', 
    'social_media_percentage', 'negative_ratio',
    'sleep_hours', 'physical_activity_min'
]

available_features = [f for f in features_to_use if f in df.columns]

if 'gender' in df.columns:
    df['gender_encoded'] = df['gender'].map({'Male':0, 'Female':1, 'M':0, 'F':1}).fillna(0)
    available_features.append('gender_encoded')

if 'platform' in df.columns:
    platform_dummies = pd.get_dummies(df['platform'].fillna('Other'), prefix='platform')
    df = pd.concat([df, platform_dummies], axis=1)
    available_features.extend(platform_dummies.columns.tolist())

X = df[available_features].fillna(0)
y = df['high_risk']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

param_grid = {
    'n_estimators': [100, 150],
    'max_depth': [5, 10, None],
    'min_samples_split': [5, 10],
    'min_samples_leaf': [2, 4],
    'class_weight': ['balanced']
}

rf = RandomForestClassifier(random_state=42)
grid_search = GridSearchCV(rf, param_grid, cv=3, scoring='accuracy', n_jobs=-1, verbose=1)
grid_search.fit(X_train, y_train)

best_model = grid_search.best_estimator_
y_pred = best_model.predict(X_test)
y_proba = best_model.predict_proba(X_test)[:, 1]

accuracy = accuracy_score(y_test, y_pred)
roc_auc = roc_auc_score(y_test, y_proba)

print(f"MODELO OPTIMIZADO")
print(f"   Accuracy: {accuracy:.3f}")
print(f"   ROC-AUC: {roc_auc:.3f}")
print(f"   Mejores parámetros: {grid_search.best_params_}")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Resultados del Modelo Optimizado', fontsize=16, fontweight='bold')

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[0,0],
            xticklabels=['Bajo Riesgo', 'Alto Riesgo'],
            yticklabels=['Bajo Riesgo', 'Alto Riesgo'])
axes[0,0].set_title('Matriz de Confusión')
axes[0,0].set_ylabel('Real')
axes[0,0].set_xlabel('Predicho')

importances = pd.DataFrame({
    'feature': available_features[:len(best_model.feature_importances_)],
    'importance': best_model.feature_importances_
}).sort_values('importance', ascending=False).head(10)

sns.barplot(x='importance', y='feature', data=importances, ax=axes[0,1], palette='viridis')
axes[0,1].set_title('Top 10 Características más Importantes')
axes[0,1].set_xlabel('Importancia')

axes[1,0].hist(y_proba[y_test==0], alpha=0.7, label='Bajo Riesgo', bins=20, color='green')
axes[1,0].hist(y_proba[y_test==1], alpha=0.7, label='Alto Riesgo', bins=20, color='red')
axes[1,0].set_title('Distribución de Probabilidades Predichas')
axes[1,0].set_xlabel('Probabilidad de Alto Riesgo')
axes[1,0].set_ylabel('Frecuencia')
axes[1,0].legend()
axes[1,0].grid(True, alpha=0.3)

from sklearn.metrics import roc_curve
fpr, tpr, _ = roc_curve(y_test, y_proba)
axes[1,1].plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC (AUC={roc_auc:.3f})')
axes[1,1].plot([0,1],[0,1],'k--', label='Aleatorio')
axes[1,1].set_title('Curva ROC')
axes[1,1].set_xlabel('Tasa de Falsos Positivos')
axes[1,1].set_ylabel('Tasa de Verdaderos Positivos')
axes[1,1].legend()
axes[1,1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('resultados_modelo_optimizado.png', dpi=150, bbox_inches='tight')

joblib.dump(best_model, 'modelo_optimizado.pkl')
joblib.dump(available_features, 'features_optimizados.pkl')

with open('metricas_optimizadas.txt', 'w') as f:
    f.write("="*50 + "\n")
    f.write("MÉTRICAS DEL MODELO OPTIMIZADO\n")
    f.write("="*50 + "\n\n")
    f.write(f"Accuracy: {accuracy:.3f}\n")
    f.write(f"ROC-AUC Score: {roc_auc:.3f}\n")
    f.write(f"Mejores parámetros: {grid_search.best_params_}\n\n")
    f.write(f"Número de características: {len(available_features)}\n")
    f.write(f"Tamaño entrenamiento: {X_train.shape}\n")
    f.write(f"Tamaño prueba: {X_test.shape}\n\n")
    
    f.write("TOP 5 CARACTERÍSTICAS:\n")
    f.write(importances.head(5).to_string(index=False))
