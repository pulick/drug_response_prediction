# src/data/fetch_drugs.py

import requests
import pandas as pd
import time

def get_smiles_for_drug(drug_name):
    """
    Fetch SMILES string for one drug from PubChem
    Simple version
    """

    # PubChem API URL
    url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{drug_name}/property/IsomericSMILES/JSON"

    try:
        # Make request
        response = requests.get(url)

        # Check if successful
        if response.status_code == 200:
            data = response.json()
            smiles = data["PropertyTable"]["Properties"][0]["IsomericSMILES"]
            return smiles
        else:
            return None

    except Exception as e:
        print(f"Could not fetch {drug_name}: {e}")
        return None


def fetch_all_drug_smiles(drug_list):
    """
    Fetch SMILES for a list of drugs
    """

    results = []

    for drug in drug_list:
        print(f"Fetching: {drug}")

        smiles = get_smiles_for_drug(drug)

        results.append({
            "drug_name": drug,
            "smiles_string": smiles
        })

        
        time.sleep(1)

    # Convert to dataframe
    df = pd.DataFrame(results)

    # Remove drugs where we got no SMILES
    df = df.dropna()

    print(f"Got SMILES for {len(df)} drugs")
    return df