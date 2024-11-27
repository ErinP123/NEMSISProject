frame: data-processing/data/csv/NEMSIS2022.db
	python -B data-processing/src/cardiac_joins.py

indicate: data-processing/data/processed/cardiac_joins.pickle
	python -B data-processing\src\outcome_predictor.py

analysis: data-processing/data/processed/cardiac_joins.pickle
	python -B data-analysis/src/pscoreanalysis.py

