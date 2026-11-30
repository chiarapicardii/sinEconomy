import pandas as pd
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS, RDF, XSD


#uploading the CSV 
df = pd.read_csv('datasets\\SINEconomy_merged.csv')

#Initializing the graph 
g = Graph()

CLV = Namespace("https://w3id.org/italia/onto/CLV#")       # Core Location Vocabulary IT 
PROJECT = Namespace("https://w3id.org/italia/onto/Project/")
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

#Iteration for each line adding them in the graph triples
for idx, row in df.iterrows():
    cup = str(row.get("COD_LOCALE_PROGETTO", f"PROJ_{idx}")).strip()
    cup = cup.replace("/", "_").replace(" ", "_")
    #cleaning the ID and converting the / in - and converting the whitespaces
    proj_uri = SIN[cup]

    g.add((proj_uri, RDF.type, EX_ONT.RemediationProject))
    g.add((proj_uri, RDF.type, PROJECT.PublicInvestmentProject))
    g.add((proj_uri, DCTERMS.identifier, Literal(cup)))

    title = str(row.get("OC_TITOLO_PROGETTO", "")).strip()
    if title and title != "nan":
        g.add((proj_uri, DCTERMS.title, Literal(title, lang="it")))

    sin_status = str(row.get("SIN_STATUS", "")).strip()
    if sin_status and sin_status != "nan":
        g.add((proj_uri, EX_ONT.sinStatus, Literal(sin_status)))

    denominazione = str(row.get("Denominazione Sito", "")).strip()
    if denominazione and denominazione != "nan":
        g.add((Literal(denominazione), RDF.type, URIRef("https://www.wikidata.org/wiki/Q5164914")))


    data_inizio = str(row.get("OC_DATA_INIZIO_PROGETTO", "")).strip()
    if data_inizio and data_inizio != "nan": 
        g.add((proj_uri, SCHEMA.startDate, Literal(data_inizio, datatype=XSD.date)))

    # economical metrics chosen: the buget and the amount spent 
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

    #LOCATIONS 
    comune = str(row.get("DEN_COMUNE", "")).strip()
    if comune and comune != "nan":
        g.add((proj_uri, CLV.hasCity, Literal(comune, lang="it")))
    provincia = str(row.get("DEN_PROVINCIA", "")).strip()
    if provincia and provincia != "nan": 
        g.add((proj_uri, CLV.hasProvince, Literal(provincia, lang="it")))

    WIKIDATA_REGIONS = {
    'ABRUZZO': 'http://www.wikidata.org/entity/Q1284',
    'BASILICATA': 'http://www.wikidata.org/entity/Q1452',
    'CALABRIA': 'http://www.wikidata.org/entity/Q1458',
    'CAMPANIA': 'http://www.wikidata.org/entity/Q1438',
    'EMILIA-ROMAGNA': 'http://www.wikidata.org/entity/Q1263',
    'FRIULI-VENEZIA GIULIA': 'http://www.wikidata.org/entity/Q1250',
    'LAZIO': 'http://www.wikidata.org/entity/Q1282',
    'LIGURIA': 'http://www.wikidata.org/entity/Q1256',
    'LOMBARDIA': 'http://www.wikidata.org/entity/Q1210',
    'MARCHE': 'http://www.wikidata.org/entity/Q1279',
    'MOLISE': 'http://www.wikidata.org/entity/Q1443',
    'PIEMONTE': 'http://www.wikidata.org/entity/Q1216',
    'PUGLIA': 'http://www.wikidata.org/entity/Q1447',
    'SARDEGNA': 'http://www.wikidata.org/entity/Q1462',
    'SICILIA': 'http://www.wikidata.org/entity/Q1460',
    'TOSCANA': 'http://www.wikidata.org/entity/Q1273',
    'UMBRIA': 'http://www.wikidata.org/entity/Q1280',
    "VALLE D'AOSTA": 'http://www.wikidata.org/entity/Q1222',
    'VENETO': 'http://www.wikidata.org/entity/Q1243',
    }
    
    regione = str(row.get("DEN_REGIONE", "")).strip()
    if regione and regione != "nan": 
        if regione in WIKIDATA_REGIONS:
           g.add((proj_uri, CLV.hasRegion, URIRef(WIKIDATA_REGIONS[regione])))
        else: 
            g.add((proj_uri, CLV.hasRegion, Literal(regione, lang="it"))) 
    

output_file = "SINEconomy_data.ttl"
g.serialize(destination=output_file, format="turtle")