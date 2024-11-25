dictionary: data/events_renamed.pickle
	python -B src/dictionary.py

eda: data/events_renamed.pickle 
	python -B src/eda.py

analysis: ../data-processing/data/imputed_merged_df.pkl
	python -B src/ttest.py
