dictionary: data/events_renamed.pickle
	python -B src/dictionary.py

eda: data/events_renamed.pickle 
	python -B src/eda.py

analysis: data-processing/data/processed/cardiac_joins.pickle
	python -B data-analysis/src/pscoreanalysis.py

