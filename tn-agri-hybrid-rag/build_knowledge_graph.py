
import json
from pathlib import Path

import networkx as nx


OUTPUT_DIR = Path("knowledge_graph")
OUTPUT_FILE = OUTPUT_DIR / "agriculture_graph.json"


def build_graph():

    graph = nx.DiGraph()

    # Central agricultural schemes
    graph.add_node(
        "Institutional Credit Facilities",
        type="Scheme",
        category="Central"
    )

    graph.add_node(
        "Integrated Cereal Development Programme (ICDP)-Rice",
        type="Scheme",
        category="Central"
    )

    graph.add_node(
        "Minikit Programme for Rice",
        type="Scheme",
        category="Central"
    )

    graph.add_node(
        "Minimum Support Price Scheme",
        type="Scheme",
        category="Central"
    )

    graph.add_node(
        "National Agricultural Insurance Scheme (NAIS)",
        type="Scheme",
        category="Central"
    )

    # Loan types
    graph.add_node("Crop Loan", type="Loan")
    graph.add_node("Produce Marketing Loan", type="Loan")
    graph.add_node("Kisan Credit Card Scheme", type="Loan")
    graph.add_node("Agricultural Term Loan", type="Loan")

    # Departments and organizations
    graph.add_node("Central Government", type="Organization")
    graph.add_node("Department of Agriculture", type="Department")
    graph.add_node("General Insurance Corporation of India", type="Organization")
    graph.add_node("Commission for Agricultural Costs and Prices", type="Organization")

    # Relationships
    graph.add_edge(
        "Institutional Credit Facilities",
        "Crop Loan",
        relationship="includes"
    )

    graph.add_edge(
        "Institutional Credit Facilities",
        "Produce Marketing Loan",
        relationship="includes"
    )

    graph.add_edge(
        "Institutional Credit Facilities",
        "Kisan Credit Card Scheme",
        relationship="includes"
    )

    graph.add_edge(
        "Institutional Credit Facilities",
        "Agricultural Term Loan",
        relationship="includes"
    )

    graph.add_edge(
        "Integrated Cereal Development Programme (ICDP)-Rice",
        "Central Government",
        relationship="sponsored_by"
    )

    graph.add_edge(
        "Minikit Programme for Rice",
        "Central Government",
        relationship="funded_by"
    )

    graph.add_edge(
        "National Agricultural Insurance Scheme (NAIS)",
        "General Insurance Corporation of India",
        relationship="implemented_by"
    )

    graph.add_edge(
        "Minimum Support Price Scheme",
        "Commission for Agricultural Costs and Prices",
        relationship="price_recommendation_by"
    )

    return graph


def save_graph(graph):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    graph_data = nx.node_link_data(graph)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            graph_data,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"Knowledge Graph saved: {OUTPUT_FILE}")


def main():

    print("Building agricultural Knowledge Graph...")

    graph = build_graph()

    print(f"Total nodes: {graph.number_of_nodes()}")
    print(f"Total relationships: {graph.number_of_edges()}")

    save_graph(graph)

    print("Knowledge Graph creation completed!")


if __name__ == "__main__":
    main()
