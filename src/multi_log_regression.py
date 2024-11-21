import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression

# Load the merged DataFrame
df = pd.read_pickle('data/merged_df.pkl')



clf = LogisticRegression(random_state=0).fit(X, y)
clf.predict(X[:2, :])
clf.predict_proba(X[:2, :])
clf.score(X, y)