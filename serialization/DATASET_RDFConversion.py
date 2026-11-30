import re
import pandas as pd
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS, RDF, RDFS, XSD


def clean_text(value: str) -> str:
    replacements = {
        "â€™": "’",
        "â€œ": "“",
        "â€": "”",
        "â€“": "–",
        "Ã²": "ò",
        "Ã ": "à",
        "Ã¬": "ì",
        "Ã©": "é",
        "Ã¨": "è",
        "Ã¹": "ù",
        "Ã‚Â": "",
        "\xa0": " ",
        "Comune di Maier?": "Comune di Maierà",
        "Comune di Petron?": "Comune di Petronà",
        "dell?Officina": "dell'Officina",
    }
    text = str(value).strip()
    for old, new in replacements.items():
        text = text.replace(old, new)
    return re.sub(r" {2,}", " ", text)


def split_values(value: str) -> list[str]:
    #in some cases in one line the output was "GIOIA SANNITICA:::SANT'ANTONIO ABATE", so this function is introduced to split them
    cleaned = clean_text(value)
    if not cleaned or cleaned == "nan":
        return []
    return [part.strip() for part in cleaned.split(":::") if part.strip()]


# uploading the CSV
df = pd.read_csv("datasets\\SINEconomy_merged.csv")

# Initializing the graph
g = Graph()

CLV = Namespace("https://w3id.org/italia/onto/CLV#")       # Core Location Vocabulary IT
PROJECT = Namespace("https://w3id.org/italia/onto/Project/")
SIN_SITE = Namespace("https://github.com/chiarapicardii/sinEconomy/project#")
EX_ONT = Namespace("https://github.com/chiarapicardii/sinEconomy/ontology#")
SIN = Namespace("https://github.com/chiarapicardii/sinEconomy/project#")
SCHEMA = Namespace("https://schema.org/")
WIKIDATA = Namespace("https://www.wikidata.org/wiki/")

g.bind("ex-ont", EX_ONT)
g.bind("dct", DCTERMS)
g.bind("clv", CLV)
g.bind("xsd", XSD)
g.bind("schema", SCHEMA)
g.bind("project", PROJECT)
g.bind("wiki", WIKIDATA)

WIKIDATA_REGIONS = {
    "ABRUZZO": "http://www.wikidata.org/entity/Q1284",
    "BASILICATA": "http://www.wikidata.org/entity/Q1452",
    "CALABRIA": "http://www.wikidata.org/entity/Q1458",
    "CAMPANIA": "http://www.wikidata.org/entity/Q1438",
    "EMILIA-ROMAGNA": "http://www.wikidata.org/entity/Q1263",
    "FRIULI-VENEZIA GIULIA": "http://www.wikidata.org/entity/Q1250",
    "LAZIO": "http://www.wikidata.org/entity/Q1282",
    "LIGURIA": "http://www.wikidata.org/entity/Q1256",
    "LOMBARDIA": "http://www.wikidata.org/entity/Q1210",
    "MARCHE": "http://www.wikidata.org/entity/Q1279",
    "MOLISE": "http://www.wikidata.org/entity/Q1443",
    "PIEMONTE": "http://www.wikidata.org/entity/Q1216",
    "PUGLIA": "http://www.wikidata.org/entity/Q1447",
    "SARDEGNA": "http://www.wikidata.org/entity/Q1462",
    "SICILIA": "http://www.wikidata.org/entity/Q1460",
    "TOSCANA": "http://www.wikidata.org/entity/Q1273",
    "UMBRIA": "http://www.wikidata.org/entity/Q1280",
    "VALLE D'AOSTA": "http://www.wikidata.org/entity/Q1222",
    "VENETO": "http://www.wikidata.org/entity/Q1243",
}

CONTAMINATED_SITE_CLASS = URIRef("https://www.wikidata.org/wiki/Q5164914")

# Iteration for each line adding them in the graph triples
for idx, row in df.iterrows():
    cup = str(row.get("COD_LOCALE_PROGETTO", f"PROJ_{idx}")).strip()
    cup = cup.replace("/", "_").replace(" ", "_")
    proj_uri = SIN[cup]

    g.add((proj_uri, RDF.type, EX_ONT.RemediationProject))
    g.add((proj_uri, RDF.type, PROJECT.PublicInvestmentProject))
    g.add((proj_uri, DCTERMS.identifier, Literal(cup)))

    title = clean_text(row.get("OC_TITOLO_PROGETTO", ""))
    if title and title != "nan":
        g.add((proj_uri, DCTERMS.title, Literal(title, lang="it")))

    sin_status = clean_text(row.get("SIN_STATUS", ""))
    if sin_status and sin_status != "nan":
        g.add((proj_uri, EX_ONT.sinStatus, Literal(sin_status)))

    denominazione = clean_text(row.get("Denominazione Sito", ""))
    if denominazione and denominazione.lower() != "nan":
        site_slug = denominazione.upper().replace(" ", "_").replace("/", "_")
        site_uri = SIN_SITE[site_slug]
        g.add((site_uri, RDF.type, CONTAMINATED_SITE_CLASS))
        g.add((site_uri, RDFS.label, Literal(denominazione, lang="it")))
        g.add((proj_uri, SCHEMA.location, site_uri))

    data_inizio = str(row.get("OC_DATA_INIZIO_PROGETTO", "")).strip()
    if data_inizio and data_inizio != "nan":
        g.add((proj_uri, SCHEMA.startDate, Literal(data_inizio, datatype=XSD.date)))

    # economical metrics chosen: the budget and the amount spent
    try:
        finanz_netto = float(row.get("OC_FINANZ_TOT_PUB_NETTO", 0.0) or 0.0)
        g.add((proj_uri, PROJECT.projectTotalCost, Literal(finanz_netto, datatype=XSD.decimal)))
    except (ValueError, TypeError):
        pass

    try:
        pct_spesa = round(float(row.get("Percentuale_spesa", 0.0) or 0.0), 2)
        g.add((proj_uri, EX_ONT.spendingPercentage, Literal(pct_spesa, datatype=XSD.decimal)))
    except (ValueError, TypeError):
        pass

    # LOCATIONS (split on ':::' into separate triples)
    for comune in split_values(row.get("DEN_COMUNE", "")):
        g.add((proj_uri, CLV.hasCity, Literal(comune, lang="it")))

    for provincia in split_values(row.get("DEN_PROVINCIA", "")):
        g.add((proj_uri, CLV.hasProvince, Literal(provincia, lang="it")))

    regione = clean_text(row.get("DEN_REGIONE", ""))
    if regione and regione != "nan":
        if regione in WIKIDATA_REGIONS:
            g.add((proj_uri, CLV.hasRegion, URIRef(WIKIDATA_REGIONS[regione])))
        else:
            g.add((proj_uri, CLV.hasRegion, Literal(regione, lang="it")))

output_file = "SINEconomy_data.ttl"
g.serialize(destination=output_file, format="turtle")