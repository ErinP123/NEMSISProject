
import pandas as pd
import statsmodels.api as sm
from sklearn.model_selection import train_test_split
from pscoreanalysis import  chidf
import numpy as np


def mlr(filepath='./data-processing/data/processed/cardiac_joins.pickle'):  
    '''encodes data for regression'''
    mlr=chidf(filepath)
    mlr['CPR_Prior'] = np.where(mlr['eArrest_05'] == '9923003', 1, 0)
    mlr['Male']=np.where(mlr['ePatient_13'] == '9906003', 1, 0)
    mlr['Epi']=np.where(mlr['eMedications_03'].isin(['317361', '328316', '330545', '727345', '727316', '314610', '1375913', '3992', '214545', '1010751', '1010759', '727386', '727347', '452470', '328314']),1,0)
    mlr['EncodeUrbanicity']=np.where(mlr['Urbanicity'].isin(['317361','328316','330545', '727345', '727316']),1,0)
    mlr['Achieved ROSC']=np.where(mlr['eArrest_12'].isin(['3012003', '3012005', '3012007']),1,0)
    mlr_urbanencode = pd.get_dummies(mlr, columns=['Urbanicity'], drop_first=False) #if true you dont get both dummies

    return mlr_urbanencode 

def logisticReg(filepath):
    '''runs logistic regression using statsmodels'''

    mlr_urbanencode=mlr(filepath)
    ###https://www.datacamp.com/tutorial/understanding-logistic-regression-python
    variables = ['CPR_Prior', 'Male', 'Epi', 'Urbanicity_Urban', 'Urbanicity_Rural']

    X = mlr_urbanencode[variables]  
    y = mlr_urbanencode['Achieved ROSC'] # Rosc

# Split the data into training and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42)
    X_train = X_train.astype({col: 'int' for col in ['Urbanicity_Urban', 'Urbanicity_Rural']})
    X_test = X_test.astype({col: 'int' for col in ['Urbanicity_Urban', 'Urbanicity_Rural']}) #changes from boolean to integer 

    X_train = sm.add_constant(X_train)
    X_test = sm.add_constant(X_test)
    #https://www.geeksforgeeks.org/logistic-regression-using-statsmodels/
    model = sm.Logit(y_train, X_train).fit()

    print(model.summary())

def main():
    filepath='./data-processing/data/processed/cardiac_joins.pickle'
    mlr(filepath)
    logisticReg(filepath)

if __name__ == "__main__":
    main()