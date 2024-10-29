# Nemsis Data Dictionary

def data_dict(key_name=None):
    """
    Prints the definition of a specified key in the Nemsis Data Dictionary, or all key-value pairs if no key is provided.
    
    Arguments:
    key_name (str, optional): The key for which the definition is required. If None, all terms are printed.
    
    Returns:
    str or None: The definition of the specified key if provided, or prints all terms if no key is specified.
    """

    key = [
        "ageinyear",
        "CPR_Care_Provided_Prior_to_EMS_Arrival",
        "eArrest_01",
        "eArrest_02",
        "eArrest_07",
        "eArrest_11",
        "eArrest_16",
        "eDispatch_01",
        "eDispatch_02",
        "eDisposition_12",
        "eDisposition_16",
        "eDisposition_17",
        "eDisposition_19",
        "eDisposition_21",
        "eDisposition_22",
        "eDisposition_23",
        "End_of_EMS_Cardiac_Arrest_Event",
        "eOutcome_01",
        "eOutcome_02",
        "ePatient_13",
        "ePatient_15",
        "ePatient_16",
        "ePayment_01",
        "ePayment_50",
        "eResponse_05",
        "eResponse_07",
        "eResponse_15",
        "eResponse_23",
        "eScene_01",
        "eScene_06",
        "eScene_07",
        "eScene_08",
        "eSituation_02",
        "eSituation_07",
        "eSituation_08",
        "eSituation_13",
        "PcrKey",
        "Urbanicity"
    ]

    value = [
        "Age in Years",
        "CPR Care Provided Prior to EMS Arrival",
        "Cardiac Arrest - Indication of the presence of a cardiac arrest at any time during this EMS event.",
        "Cardiac Arrest Etiology - Indication of the etiology or cause of the cardiac arrest (classified as cardiac, non-cardiac, etc.).",
        "AED Use Prior to EMS Arrival - Documentation of AED use Prior to EMS Arrival.",
        "First Monitored Arrest Rhythm of the Patient 1",
        "Reason CPR/Resuscitation Discontinued",
        "Dispatch Reason - the dispatch reason reported to the responding unit.",
        "EMD Performed - Indication of whether Emergency Medical Dispatch was performed for this EMS event.",
        "Patient & Incident Disposition",
        "EMS Transport Method - The method of transport by this EMS Unit.",
        "Transport Mode from Scene - Indication whether the transport was emergent or non-emergent.",
        "Final Patient Acuity - The acuity of the patient's condition after EMS care.",
        "Type of Destination - The type of destination the patient was delivered or transferred to.",
        "Hospital In-Patient Destination - The location within the hospital that the patient was taken directly by EMS (e.g., Cath Lab, ICU, etc.).",
        "Hospital Capability - The primary hospital capability associated with the patient's condition for this transport (e.g., Trauma, STEMI, Peds, etc.).",
        "End of EMS Cardiac Arrest Event (e.Arrest.18)",
        "Emergency Department Disposition - The known disposition of the patient from the Emergency Department (ED).",
        "Hospital Disposition - The known disposition of the patient from the hospital, if admitted.",
        "Gender - The patient's gender.",
        "Age - The patient's age (either calculated from date of birth or best approximation).",
        "Age Units - The unit used to define the patient's age.",
        "Primary Method of Payment - The primary method of payment or type of insurance associated with this EMS encounter.",
        "CMS Service Level - The CMS service level for this EMS encounter.",
        "Type of Service Requested - The type of service or category of service requested of the EMS Agency responding for this specific EMS event.",
        "Unit Transport and Equipment Capability - The transport and equipment capabilities of the EMS Unit which responded to this specific EMS event.",
        "LevelofCareofThisUnit - The level of care (BLS or ALS) the unit is able to provide based on the units' treatment capabilities for this EMS response.",
        "Response Mode to Scene - The indication whether the response was emergent or non-emergent. An emergent response is an immediate response.",
        "First EMS Unit on Scene - Documentation that this EMS Unit was the first EMS Unit among all EMS Agencies on the Scene.",
        "Number of Patients at Scene - Indicator of how many total patients were at the scene.",
        "Mass Casualty Incident - Indicator if this event would be considered a mass casualty incident (overwhelmed existing EMS resources).",
        "Triage Classification for MCI Patient - The color associated with the initial triage assessment/classification of the MCI patient.",
        "Possible Injury - Indication whether or not there was an injury.",
        "Chief Complaint Anatomic Location - The primary anatomic location of the chief complaint as identified by EMS personnel.",
        "Chief Complaint Organ System - The primary organ system of the patient injured or medically affected.",
        "Initial Patient Acuity - The acuity of the patient's condition upon EMS arrival at the scene",
        "Primary Key - is the unique ID for each record contained in each table and can be used to match elements across tables associated with the same EMS event.",
        "Urbanicity is based on the county in which the agency is located. Can be Frontier, Rural, Suburban or Urban"
    ]

    # Create a dictionary from keys and values
    dictionary = dict(zip(key, value))

    # Print all terms if no specific key is provided
    if key_name is None:
        for k, v in dictionary.items():
            print(f"{k}: {v}\n")
    else:
        # Print the definition for the specified key or a message if key is not found
        print(dictionary.get(key_name, "Key not found in the Nemsis Data Dictionary."))

def main():
    data_dict(None)

if __name__ == "__main__":
    main()
