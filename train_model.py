"""
FraudShield — Model Training Script
Run: python train_model.py
"""
import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
import pandas as pd, numpy as np, pickle, re, os, scipy.sparse as sp, warnings, tensorflow as tf
sms_path = os.path.join(os.path.dirname(__file__), 'sms_dataset.csv')
# Load datasets
df = pd.read_csv(sms_path, encoding='latin-1')


print(df.head())
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, precision_score, recall_score, classification_report, confusion_matrix
warnings.filterwarnings('ignore')

#data preprocessing
df= df[['v1','v2']]
df.columns=['label','text']
df['Label']=df['label'].map({'ham':0,'spam':1})
X=df['text']
y=df['Label']
#feature extraction
tfidf=TfidfVectorizer(stop_words='english', max_features=3000)
x=tfidf.fit_transform(df['text'])
y=df['Label']
#train test split
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
#model training of Random Forest Classifier
rf=RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(x_train, y_train)
rf_pred=rf.predict(x_test)
#model training of Multinomial Naive Bayes
nb=MultinomialNB()
nb.fit(x_train,y_train)
nb_pred=nb.predict(x_test)
#model training of Logistic Regression
lr=LogisticRegression()
lr.fit(x_train,y_train)
lr_pred=lr.predict(x_test)
#model training of Support Vector Machine
svm=SVC(kernel='linear', random_state=42)
svm.fit(x_train,y_train)
svm_pred=svm.predict(x_test)
#accuracy, precision, recall, confusion matrix and classification report of random forest classifier
accuracy=accuracy_score(y_test,rf_pred)
precision=precision_score(y_test,rf_pred)
recall=recall_score(y_test,rf_pred)
cm_rf = confusion_matrix(y_test, rf_pred)   
#accuracy, precision, recall, confusion matrix and classification report of Multinomial Naive Bayes
accuracy_nb=accuracy_score(y_test,nb_pred)
precision_nb=precision_score(y_test,nb_pred)
recall_nb=recall_score(y_test,nb_pred)
cm_nb = confusion_matrix(y_test, nb_pred)
#accuracy, precision, recall, confusion matrix and classification report of logistic regression
accuracy_lr=accuracy_score(y_test,lr_pred)
precision_lr=precision_score(y_test,lr_pred)
recall_lr=recall_score(y_test,lr_pred)
cm_lr = confusion_matrix(y_test, lr_pred)
#accuracy, precision, recall, confusion matrix and classification report of support vector machine
accuracy_svm=accuracy_score(y_test,svm_pred)
precision_svm=precision_score(y_test,svm_pred)
recall_svm=recall_score(y_test,svm_pred)
cm_svm = confusion_matrix(y_test, svm_pred)
print("\n Model Evaluation of Random Forest Classifier:")
print("Accuracy:",round(accuracy*100,2),"%")
print("precision:",round(precision*100,2),"%")
print("recall:",round(recall*100,2),"%")
print("Confusion Matrix:\n", cm_rf)
print("\n detailed Report:\n" )
print(classification_report(y_test,rf_pred))
#accuracy, precision, recall, confusion matrix and classification report of Multinomial Naive Bayes
accuracy_nb=accuracy_score(y_test,nb_pred)
precision_nb=precision_score(y_test,nb_pred)
recall_nb=recall_score(y_test,nb_pred)
cm_rf = confusion_matrix(y_test, rf_pred)
cm_nb = confusion_matrix(y_test, nb_pred)
print("\n Multinomial Naive Bayes Evaluation:")
print("Accuracy:",round(accuracy_nb*100,2),"%")
print("precision:",round(precision_nb*100,2),"%")
print("recall:",round(recall_nb*100,2),"%")
print("Confusion Matrix:\n", cm_nb)
print("\n detailed Report:\n" )
print(classification_report(y_test,nb_pred))

# model evaluation of logistic regression
print("\n Logistic Regression Evaluation:")
print("Accuracy:",round(accuracy_lr*100,2),"%")
print("precision:",round(precision_lr*100,2),"%")
print("recall:",round(recall_lr*100,2),"%")
print("Confusion Matrix:\n", cm_lr)
print("\n detailed Report:\n" )
print(classification_report(y_test,lr_pred))
# model evaluation of support vector machine
print("\n Support Vector Machine Evaluation:")
print("Accuracy:",round(accuracy_svm*100,2),"%")
print("precision:",round(precision_svm*100,2),"%")
print("recall:",round(recall_svm*100,2),"%")
print("Confusion Matrix:\n", cm_svm)
print("\n detailed Report:\n" )
print(classification_report(y_test,svm_pred))

#model saving of Random Forest Classifier and TfidfVectorizer using pickle
model_path = os.path.join(os.path.dirname(__file__), 'rf_model.pkl')
with open(model_path, 'wb') as f:
    pickle.dump(rf, f)
tfidf_path = os.path.join(os.path.dirname(__file__), 'tfidf.pkl')
with open(tfidf_path, 'wb') as f:
    pickle.dump(tfidf, f)
    print("Model and Tfidf trained and saved successfully.")
    # model saving of Multinomial Naive Bayes using pickle
    model_path_nb = os.path.join(os.path.dirname(__file__), 'nb_model.pkl')
with open(model_path_nb, 'wb') as f:
    pickle.dump(nb, f)
    print("Multinomial Naive Bayes Model trained and saved successfully.")
# model saving of Logistic Regression using pickle
model_path_lr = os.path.join(os.path.dirname(__file__), 'lr_model.pkl')
with open(model_path_lr, 'wb') as f:
    pickle.dump(lr, f)
    print("Logistic Regression Model trained and saved successfully.")
# model saving of Support Vector Machine using pickle
model_path_svm = os.path.join(os.path.dirname(__file__), 'svm_model.pkl')
with open(model_path_svm, 'wb') as f:
    pickle.dump(svm, f)
    print("Support Vector Machine Model trained and saved successfully.")
    # =========================
# 🔥 KERAS CNN MODEL
# =========================
# =========================
# 🔥 KERAS CNN MODEL
# =========================

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Conv1D, GlobalMaxPooling1D, Dense, Input
from tensorflow.keras.layers import TextVectorization
import numpy as np

# 1. Data ko "1D array" mein convert karna zaroori hai (Fix for Rank-2 error)
X_train_cnn = df['text'].astype(str).values 
y_train_cnn = df['Label'].values

# 2. Text preprocessing layer
vectorizer = TextVectorization(
    max_tokens=10000,
    output_mode='int',
    output_sequence_length=100
)

# Adapt on text data
vectorizer.adapt(X_train_cnn)

# 3. Build CNN model
cnn_model = Sequential([
    Input(shape=(1,), dtype="string"), # Explicit input layer for stability
    vectorizer,
    Embedding(input_dim=10000, output_dim=128),
    Conv1D(128, 5, activation='relu'),
    GlobalMaxPooling1D(),
    Dense(64, activation='relu'),
    Dense(1, activation='sigmoid')
])

cnn_model.compile(
    loss='binary_crossentropy',
    optimizer='adam',
    metrics=['accuracy']
)

print(" Training FraudShield CNN Model...")

# 4. Train model (Using fixed 1D data)
cnn_model.fit(
    X_train_cnn, 
    y_train_cnn,
    epochs=5,
    batch_size=32,
    validation_split=0.2
)

# 5. Save full model (IMPORTANT)
# dhyan dein: keras_detector.py isi 'keras_model' folder ko dhundega
keras_path = os.path.join(os.path.dirname(__file__), 'keras_model')
cnn_model.save(keras_path)

print("✅ Keras CNN model trained and saved successfully.")

def get_dataset():
    return df