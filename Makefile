dictionary: data-analysis/data/events_renamed.pickle
	python -B data-analysis/src/dictionary.py

eda: data-analysis/data/events_renamed.pickle 
	python -B data-analysis/src/eda.py

pickle: data-processing/data/csv/NEMSIS2022.db
	python -B data-processing/src/cardiac_joins.py

analysis: data-processing/data/processed/cardiac_joins.pickle
	@echo "Analyzing features..."
	python -B data-analysis/src/pscoreanalysis.py
	@echo "Analyzing Epinephrine usage..."
	python -B data-analysis/src/epi.py


imputation: data-processing/data/processed/cardiac_joins.pickle
	@echo "Imputing dead or alive..."
	python -B data-analysis\src\outcome_predictor.py