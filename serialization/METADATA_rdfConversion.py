import pandas as pd 
import os 
from rdflib import Graph, Literal, Namespace, RDF, URIRef 
from rdflib.namespace import FOAF, XSD, DCTERMS, PROV, RDFS

#Reading the csv of the merged file 
df = pd.read_csv('datasets\\SINEconomy_merged.csv')

#defining the Namespaces and initializing the graph 
DCAT = Namespace("http://www.w3.org/ns/dcat#")
DCT = DCTERMS
DCATAPIT = Namespace("http://dati.gov.it/onto/dcatapit#")
PROV = Namespace("http://www.w3.org/ns/prov#")
CC = Namespace("http://creativecommons.org/ns#")
SIN = Namespace("https://github.com/chiarapicardii/sinEconomy/#") 


g = Graph() 
#binding the namespaces to the graph 
g.bind("dcat", DCAT)
g.bind("dcatapit", DCATAPIT)
g.bind("dct", DCT)
g.bind("prov", PROV)
g.bind("cc", CC)
g.bind("foaf", FOAF)
g.bind("xsd", XSD)
g.bind("sin", SIN)

#Catalog URI
catalog_uri = SIN["catalog"] 
dataset_uri = SIN["dataset/SINEconomy_merged"]
distribution_csv_uri = SIN["datasets/SINEconomy_merged.csv"] 
distribution_ttl_uri = SIN["serialization/SINEconomy_data.ttl"]
license_uri = URIRef("https://creativecommons.org/licenses/by/4.0/")

#Author URI 
author_uri = SIN["agent/author"]
g.add((author_uri, RDF.type, DCATAPIT.Agent))
g.add((author_uri, DCT.identifier, Literal("unibo:student:chiara.picardi2@studio.unibo.it")))
g.add((author_uri, RDF.type, FOAF.Agent ))
g.add((author_uri,FOAF.name, Literal("Chiara Picardi")))

#license
g.add((license_uri, RDF.type, CC.License)) 
g.add((license_uri, CC.legalcode, URIRef("http://creativecommons.org/licenses/by/4.0/")))
g.add((license_uri, CC.permits, CC.Reproduction))
g.add((license_uri, CC.permits, CC.Distribution))
g.add((license_uri, CC.permits, CC.DerivativeWorks))
g.add((license_uri, CC.requires, CC.Attribution))
g.add((license_uri, RDFS.label, Literal("Creative Commons CC-BY 4.0", lang="en")))

#CATALOG 
g.add((catalog_uri, RDF.type, DCAT.Catalog))
g.add((catalog_uri, RDF.type, DCATAPIT.Catalog))
g.add((catalog_uri, DCT.title, Literal("Catalog merged SIN and OpenCoesione", lang="en")))
g.add((catalog_uri, DCT.description, Literal("Open Data Catalog on public investments and decontamination policies for National Interest Sites (SIN) in Italy.", lang="en")))
g.add((catalog_uri, DCT.modified, Literal("2026-12-17", datatype=XSD.date))) 
g.add((catalog_uri, DCT.modified, Literal("2026-12-17", datatype=XSD.date)))
g.add((catalog_uri, DCAT.dataset, dataset_uri))
g.add((catalog_uri, DCT.publisher, author_uri))


#DATASET 
g.add((dataset_uri, RDF.type, DCAT.Dataset))
g.add((dataset_uri, RDF.type, DCATAPIT.Dataset))
g.add((dataset_uri, RDF.type, PROV.Entity))

g.add((dataset_uri, DCT.identifier, Literal("SINEconomy_merged")))
g.add((dataset_uri, DCT.title, Literal("Dataset decontamination and expenses")))
g.add((dataset_uri, DCT.description, Literal("Merged dataset on public expenses for decontamination policies in the areas of most national interest.")))

g.add((dataset_uri, DCAT.theme, URIRef("http://publications.europa.eu/resource/authority/data-theme/ENVI")))
g.add((dataset_uri, DCT.license, license_uri))
g.add((dataset_uri, DCT.publisher, author_uri))
g.add((dataset_uri, DCT.rightsHolder, author_uri))

#Two instances: the csv and the ttl 
g.add((dataset_uri, DCAT.distribution, distribution_csv_uri))
g.add((dataset_uri, DCAT.distribution, distribution_ttl_uri))


#Data provenance (PROV-O)
g.add((dataset_uri, PROV.wasDerivedFrom, URIRef("https://opencoesione.gov.it/it/opendata/dataset/focus_bonifiche_1/")))
g.add((dataset_uri, PROV.wasDerivedFrom, URIRef("https://bonifichesiticontaminati.mite.gov.it/sin/anagrafica-denominazione-caratteristiche/")))


#Distribution 
g.add((distribution_csv_uri, RDF.type, DCAT.Distribution))
g.add((distribution_csv_uri, RDF.type, DCATAPIT.Distribution))
g.add((distribution_csv_uri, DCT.title, Literal("Distribution CSV SINEconomy_merged")))
g.add((distribution_csv_uri, DCT.format, URIRef("http://publications.europa.eu/resource/authority/file-type/CSV")))
g.add((distribution_csv_uri, DCT.license, license_uri))
g.add((distribution_csv_uri, DCAT.accessURL, URIRef("https://github.com/chiarapicardii/sinEconomy/datasets/SINEconomy_merged.csv")))

g.add((distribution_ttl_uri, RDF.type, DCAT.Distribution))
g.add((distribution_ttl_uri, RDF.type, DCATAPIT.Distribution))
g.add((distribution_ttl_uri, DCT.title, Literal("Distribution Linked Open Data Turtle SINEconomy", lang="en")))
g.add((distribution_ttl_uri, DCT.format, URIRef("http://publications.europa.eu/resource/authority/file-type/RDF_TURTLE")))
g.add((distribution_ttl_uri, DCT.license, license_uri))
g.add((distribution_ttl_uri, DCAT.accessURL, URIRef("https://github.com/chiarapicardii/sinEconomy/blob/main/SINEconomy_data.ttl")))

os.makedirs("serialization", exist_ok=True)
output_file = os.path.join("serialization", "METADATA_SINEconomy_serialized.ttl")

with open(output_file, "w", encoding="utf-8") as f: 
    f.write(g.serialize(format="turtle"))

print(f"Serialization completed! File saved in {output_file}")