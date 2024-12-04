# first few sets of instructions in makefile from AFihn repo
# instructions to uncorrupt, unzip, and turn from txt to csv
$(unzipped_csvs) &: ./data/repaired/ASCII\ 2022_repaired.zip
	unzip -jo "./data/repaired/ASCII 2022_repaired.zip" -d ./data/interim
	touch -c ./data/interim/*

# The zip file from NEMSIS is corrupted and must be repaired before unzipping
./data/repaired/ASCII\ 2022_repaired.zip: ./data/raw/ASCII\ 2022.zip
	zip -FFfz "./data/raw/ASCII 2022.zip" --out "./data/repaired/ASCII 2022_repaired.zip"

unzipped_csvs = ./data/interim/ComputedElements.txt \
                ./data/interim/EINJURY_01REF.txt \
                ./data/interim/EPROCEDURES_03REF.txt \
                ./data/interim/ESITUATION_09REF.txt \
                ./data/interim/ESITUATION_10REF.txt \
                ./data/interim/ESITUATION_11REF.txt \
                ./data/interim/ESITUATION_12REF.txt \
                ./data/interim/FACTPCRADDITIONALRESPONSEMODE.txt \
                ./data/interim/FACTPCRADDITIONALSYMPTOM.txt \
                ./data/interim/FACTPCRADDITIONALTRANSPORTMODE.txt \
                ./data/interim/FACTPCRALCOHOLDRUGUSEINDICATOR.txt \
                ./data/interim/FACTPCRARRESTCPRPROVIDED.txt \
                ./data/interim/FACTPCRARRESTRESUSCITATION.txt \
                ./data/interim/FACTPCRARRESTRHYTHMDESTINATION.txt \
                ./data/interim/FACTPCRARRESTROSC.txt \
                ./data/interim/FACTPCRARRESTWITNESS.txt \
                ./data/interim/FACTPCRBARRIERTOCARE.txt \
                ./data/interim/FACTPCRCAUSEOFINJURY.txt \
                ./data/interim/FACTPCRDESTINATIONREASON.txt \
                ./data/interim/FACTPCRDESTINATIONTEAM.txt \
                ./data/interim/FACTPCRDISPATCHDELAY.txt \
                ./data/interim/FACTPCRINJURYRISKFACTOR.txt \
                ./data/interim/FACTPCRMEDICATION.txt \
                ./data/interim/FACTPCRPRIMARYIMPRESSION.txt \
                ./data/interim/FACTPCRPRIMARYSYMPTOM.txt \
                ./data/interim/FACTPCRPROCEDURE.txt \
                ./data/interim/FACTPCRPROTOCOL.txt \
                ./data/interim/FACTPCRRESPONSEDELAY.txt \
                ./data/interim/FACTPCRSCENEDELAY.txt \
                ./data/interim/FACTPCRSECONDARYIMPRESSION.txt \
                ./data/interim/FACTPCRTRANSPORTDELAY.txt \
                ./data/interim/FACTPCRTRAUMACRITERIA.txt \
                ./data/interim/FACTPCRTURNAROUNDDELAY.txt \
                ./data/interim/FACTPCRVITAL.txt \
                ./data/interim/FACTPCRWORKRELATEDEXPOSURE.txt \
                ./data/interim/PCRMEDCOMPGROUP.txt \
                ./data/interim/PCRPATIENTRACEGROUP.txt \
                ./data/interim/PCRPROCCOMPGROUP.txt \
                ./data/interim/PCRVITALECGGROUP.txt \
                ./data/interim/PCRVITALECGINTERPRETATIONGROUP.txt \
                ./data/interim/PCRVITALGLASGOWQUALIFIERGROUP.txt \
                ./data/interim/Pub_PCRevents.txt

# files based on article analysis and stakeholder interest
target_tables = ./data/interim/Pub_PCRevents.txt \
				./data/interim/ComputedElements.txt \
				./data/interim/FACTPCRARRESTROSC.txt \
				./data/interim/FACTPCRARRESTWITNESS.txt \
				./data/interim/FACTPCRMEDICATION.txt \
				./data/interim/FACTPCRALCOHOLDRUGUSEINDICATOR.txt \
				./data/interim/FACTPCRARRESTCPRPROVIDED.txt \
				./data/interim/FACTPCRARRESTRESUSCITATION.txt \
				./data/interim/FACTPCRDISPATCHDELAY.txt \
				./data/interim/FACTPCRPRIMARYIMPRESSION.txt \
				./data/interim/FACTPCRPRIMARYSYMPTOM.txt \
				./data/interim/FACTPCRRESPONSEDELAY.txt \
				./data/interim/FACTPCRSCENEDELAY.txt \
				./data/interim/FACTPCRTRANSPORTDELAY.txt \
				./data/interim/FACTPCRVITAL.txt \
				./data/interim/FACTPCRPROCEDURE.txt \
				./data/interim/PCRPATIENTRACEGROUP.txt \
				./data/interim/FACTPCRARRESTRHYTHMDESTINATION.txt \
				./data/interim/FACTPCRSECONDARYIMPRESSION.txt \
				./data/interim/FACTPCRADDITIONALSYMPTOM.txt 

# Pub_PCRevents.txt uses a multi-character delimiter, 
# this caused issues for Afihn with import
# also causes issues with sqlite import csv to file
# add additional conversions if additional target_tables needed for analysis
# this does take quite some time
# Converting .txt files to .csv using sed (target_tables files)
./data/csv/%.csv: ./data/interim/%.txt 
	@echo "Converting $< to $@..."
	@sed 's/~|~/|/g' $< > $@
	@echo "Converted $< to $@"

# Default rule to convert all .txt files in target_tables to .csv files
csvs: $(patsubst ./data/interim/%.txt, ./data/csv/%.csv, $(target_tables))

database: csvs
	./src/make_DB.sh 
clean:
	find ./data/processed/ -type f -not -name '.gitignore' -delete
	find ./data/csv/ -type f -not -name '.gitignore' -delete
	find ./data/interim/ -type f -not -name '.gitignore' -delete
	find ./data/repaired/ -type f -not -name '.gitignore' -delete