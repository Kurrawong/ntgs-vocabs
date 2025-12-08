from pathlib import Path
from datetime import datetime
from rdflib import Graph, URIRef, Literal
from rdflib.namespace import DCTERMS, RDF, SDO, SKOS, XSD
from vocexcel.convert import excel_to_rdf

vocexcel_folder = Path(__file__).parent / "vocexcel"
vocabs_folder = Path(__file__).parent.parent / "vocabs"

files = [
    "AgeRelativeMineral.xlsx",
    "CoxClassification.xlsx",
    "Direction.xlsx",
    "ExplorationMethod.xlsx",
    "Facies.xlsx",
    "GrainSize.xlsx",
    "HostRockRelationship.xlsx",
    "Lamination.xlsx",
    "Lithology.xlsx",
    "LithologyQualifier.xlsx",
    "LocationRelativeOre.xlsx",
    "MiningMethod.xlsx",
    "ModelGenesis.xlsx",
    "OreBodyShape.xlsx",
    "OreControl.xlsx",
    "OreTexture.xlsx",
    "OverallStyle.xlsx",
    "Size.xlsx",
    "Structure.xlsx",
    "WallrockAlteration.xlsx",
    "WeatheringEffect.xlsx",
]

cs_iris = []

for f in sorted(files):
    print(f"Converting {f}")
    output_file = vocabs_folder / Path(f).with_suffix(".ttl")
    g = excel_to_rdf(vocexcel_folder / f, output_format="graph")
    # remove agent
    g.remove((URIRef("https://linked.data.gov.au/org/ntgs"), None, None))
    g.serialize(destination=output_file, format="longturtle")

    cs_iri = g.value(predicate=RDF.type, object=SKOS.ConceptScheme)
    print(cs_iri)
    cs_iris.append(cs_iri)

# catalogue_file = Path(__file__).parent.parent / "background" / "catalogue.ttl"
# catalogue_iri = URIRef("https://linked.data.gov.au/dataset/ntgs-vocabs")

# g = Graph().parse(catalogue_file)
# for cs_iri in cs_iris:
#     g.add((catalogue_iri, DCTERMS.hasPart, cs_iri))
# g.remove((catalogue_iri, SDO.dateModified, None))
# g.add((catalogue_iri, SDO.dateModified, Literal(datetime.now().isoformat(), datatype=XSD.date)))
# g.serialize(destination=catalogue_file, format="longturtle")