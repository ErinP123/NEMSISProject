import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_curve, roc_auc_score, confusion_matrix, classification_report
from sklearn.metrics import cohen_kappa_score  # Import for Kappa Agreement

# Import the clean_dataframe and outcome_predictor functions
from outcome_predictor import clean_dataframe, outcome_predictor

# Logistic Regression Function
def logistic_regression_analysis(df, target_col='binary_outcome', feature_cols=None):
    """
    Perform logistic regression analysis on the dataset.
    Returns the fitted model and predicted probabilities.
    """
    if feature_cols is None:
        feature_cols = ['EMSSystemResponseTimeMin', 'eArrest_05', 'eDisposition_12', 'ePatient_13'] 
    X = pd.get_dummies(df[feature_cols], drop_first=True)  # Handle categorical variables
    y = df[target_col]
    
    # Split the data into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    
    # Fit the logistic regression model
    model = LogisticRegression(max_iter=1000, random_state=42)
    model.fit(X_train, y_train)
    
    # Predict probabilities for ROC curve
    y_pred_prob = model.predict_proba(X_test)[:, 1]
    
    return model, X_test, y_test, y_pred_prob

# ROC Curve Function
def plot_roc_curve(y_test, y_pred_prob):
    """
    Plots the ROC curve using seaborn.
    """
    fpr, tpr, _ = roc_curve(y_test, y_pred_prob)
    auc_score = roc_auc_score(y_test, y_pred_prob)
    
    plt.figure(figsize=(8, 6))
    sns.lineplot(x=fpr, y=tpr, label=f'ROC Curve (AUC = {auc_score:.2f})')
    plt.plot([0, 1], [0, 1], linestyle='--', color='gray', label='Chance')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('Receiver Operating Characteristic (ROC) Curve')
    plt.legend()
    plt.grid()
    plt.show()

# Confusion Matrix, TPR/TNR, and Kappa Agreement
def evaluate_model_performance(y_test, y_pred, threshold=0.5):
    """
    Evaluate model performance using confusion matrix, TPR, TNR, and Kappa Agreement.
    """
    y_pred_class = (y_pred >= threshold).astype(int)
    cm = confusion_matrix(y_test, y_pred_class)
    tn, fp, fn, tp = cm.ravel()
    
    # Calculate TPR and TNR
    tpr = tp / (tp + fn)  # Sensitivity
    tnr = tn / (tn + fp)  # Specificity
    
    # Calculate Kappa Agreement
    kappa = cohen_kappa_score(y_test, y_pred_class)
    
    print("Confusion Matrix:")
    print(cm)
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred_class))
    print(f"\nTrue Positive Rate (TPR): {tpr:.2f}")
    print(f"True Negative Rate (TNR): {tnr:.2f}")
    print(f"Kappa Agreement: {kappa:.2f}")

# Sensitivity Analysis Function
def sensitivity_analysis(df):
    """
    Perform sensitivity analysis by adjusting thresholds or using multiple imputation.
    """
    # Example sensitivity analysis: Adjusting thresholds
    thresholds = [0.3, 0.5, 0.7]
    for threshold in thresholds:
        print(f"\nSensitivity Analysis for Threshold = {threshold}")
        y_test, y_pred = df['y_test'], df['y_pred_prob']
        evaluate_model_performance(y_test, y_pred, threshold=threshold)

# Main Function
def main():
    # Load and clean the DataFrame
    df = clean_dataframe(filepath='./data-processing/data/processed/cardiac_joins.pickle')
    df = outcome_predictor(df)
    
    # Lump Wilderness with Rural and Suburban with Urban
    df['Urbanicity'] = df['Urbanicity'].replace({'Wilderness': 'Rural', 'Suburban': 'Urban'})
    
    # Perform Logistic Regression
    model, X_test, y_test, y_pred_prob = logistic_regression_analysis(df, target_col='binary_outcome',
                                                                      feature_cols=['Urbanicity', 'EMSSystemResponseTimeMin'])
    
    # Add test results to the DataFrame for further analysis
    df['y_test'] = y_test
    df['y_pred_prob'] = y_pred_prob
    
    # Plot ROC Curve
    plot_roc_curve(y_test, y_pred_prob)
    
    # Evaluate Confusion Matrix, TPR/TNR, and Kappa Agreement
    evaluate_model_performance(y_test, y_pred_prob)
    
    # Perform Sensitivity Analysis
    sensitivity_analysis(df)

if __name__ == "__main__":
    main()
