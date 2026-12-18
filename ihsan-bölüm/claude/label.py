import requests

WIKIDATA_URL = "https://query.wikidata.org/sparql"
HEADERS = {"User-Agent": "interactoa-uni-project/0.1"}  

TYPES = {
    "http://www.wikidata.org/entity/Q7187": "gene",
    "http://www.wikidata.org/entity/Q427087": "sRNA",
}


def label_name(name):
    # Find items whose English name is exactly `name`, and get their "instance of"
    query = """
    SELECT ?type WHERE {
      ?item rdfs:label "%s"@en .
      ?item wdt:P31 ?type .
    }
    """ % name

    response = requests.get(WIKIDATA_URL, params={"query": query, "format": "json"}, headers=HEADERS)
    rows = response.json()["results"]["bindings"]

    for row in rows:
        type_url = row["type"]["value"]
        if type_url in TYPES:
            return TYPES[type_url]
    return "unknown"


def label_names(names):
    return {name: label_name(name) for name in names}


if __name__ == "__main__":
    print(label_names(["csgF", "GcvB", "RprA", "zzzQ"]))

    from step1_extract import extract_names

    question = "What does GcvB do to csgF?"
    names = extract_names(question)
    print(question, "->", names, "->", label_names(names))