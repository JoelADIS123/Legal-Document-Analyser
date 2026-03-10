import spacy
import re

# Load English NLP model
nlp = spacy.load("en_core_web_sm")

# Sample legal contract (replace this with reading from a file if needed)
contract_text = """
This Agreement is made on the 1st day of September 2025 between ABC Corporation, a company incorporated under the laws of India, having its principal office at Mumbai (hereinafter referred to as "Party A") and XYZ Ltd., headquartered in Bangalore (hereinafter referred to as "Party B").

Party A agrees to provide software development services to Party B for a term of 12 months. Payment of $50,000 will be made upon successful project completion.

In case of breach of agreement, the violating party will pay damages up to $100,000.

This contract may be terminated with 30 days’ notice by either party.
"""

# Run NLP
doc = nlp(contract_text)

# Function to extract parties
def extract_parties(doc):
    parties = []
    for ent in doc.ents:
        if ent.label_ == "ORG":
            parties.append(ent.text)
    return list(set(parties))

# Function to extract dates
def extract_dates(doc):
    return [ent.text for ent in doc.ents if ent.label_ == "DATE"]

# Function to extract money references
def extract_money(doc):
    return [ent.text for ent in doc.ents if ent.label_ == "MONEY"]

# Function to extract potential termination clause
def extract_termination_clause(text):
    pattern = re.compile(r'(terminated.*?\.|termination.*?\.|cancelled.*?\.)', re.IGNORECASE)
    return pattern.findall(text)

# Run extractions
parties = extract_parties(doc)
dates = extract_dates(doc)
money = extract_money(doc)
termination_clauses = extract_termination_clause(contract_text)

# Display results
print("\n📄 Extracted Information:")
print("Parties Involved:", parties)
print("Dates Mentioned:", dates)
print("Money Terms:", money)
print("Termination Clauses:")
for clause in termination_clauses:
    print(" -", clause.strip())