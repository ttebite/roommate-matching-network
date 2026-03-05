import networkx as nx
import matplotlib.pyplot as plt


class RoommateGraph(nx.Graph):
    """
    A graph where each node is a person and edges represent potential roommate
    matches. Each person has preferences stored as node attributes.
    """

    def add_person(
        self,
        name: str,
        quiet_loud: str,
        morning_night: str,
        clean_dirty: str
    ) -> None:
        """
        Adds a person node with 3 preference attributes.

        Parameters:
            name: person name (node id)
            quiet_loud: "quiet" or "loud"
            morning_night: "morning" or "night"
            clean_dirty: "clean" or "dirty"

        Returns:
            None
        """
        self.add_node(
            name,
            quiet_loud=quiet_loud,
            morning_night=morning_night,
            clean_dirty=clean_dirty
        )

    def compatibility_score(self, person1: str, person2: str) -> int:
        """
        Computes how compatible two people are based on matching preferences.
        Score is 0-3 (one point for each preference that matches).

        Parameters:
            person1: first person name
            person2: second person name

        Returns:
            An integer score from 0 to 3.
        """
        p1 = self.nodes[person1]
        p2 = self.nodes[person2]

        score = 0
        if p1["quiet_loud"] == p2["quiet_loud"]:
            score += 1
        if p1["morning_night"] == p2["morning_night"]:
            score += 1
        if p1["clean_dirty"] == p2["clean_dirty"]:
            score += 1

        return score

    def find_best_matches(self, person: str, top_n: int = 3) -> list[tuple[str, int]]:
        """
        Finds the best roommate matches for a given person.
        This checks all other people in the graph and returns the top matches,
        sorted by highest compatibility score, then by name.

        Parameters:
            person: the person to find matches for
            top_n: how many matches to return

        Returns:
            A list of (match_name, score) tuples.
        """
        results = []

        for other in self.nodes:
            if other != person:
                score = self.compatibility_score(person, other)
                results.append((other, score))

        results.sort(key=lambda x: (-x[1], x[0]))
        return results[:top_n]

    def connect_matches(self, min_score: int = 2) -> None:
        """
        Adds edges between people who are compatible enough.

        An edge is added if two people have a compatibility score
        of at least min_score. The score is saved as an edge attribute.

        Parameters:
            min_score: minimum score (0-3) required to connect two people

        Returns:
            None
        """
        people = list(self.nodes)

        for i in range(len(people)):
            for j in range(i + 1, len(people)):
                p1 = people[i]
                p2 = people[j]
                score = self.compatibility_score(p1, p2)
                if score >= min_score:
                    self.add_edge(p1, p2, score=score)


rg = RoommateGraph()

rg.add_person("Ava", "quiet", "morning", "clean")
rg.add_person("Ben", "loud", "night", "dirty")
rg.add_person("Chris", "quiet", "night", "clean")
rg.add_person("Dina", "quiet", "morning", "dirty")
rg.add_person("Eli", "quiet", "morning", "clean")

rg.connect_matches(min_score=2)

# Visualization
pos = nx.spring_layout(rg, k=1.2, seed=42)

nx.draw_networkx_nodes(rg, pos, node_size=1500)
nx.draw_networkx_labels(rg, pos)
nx.draw_networkx_edges(rg, pos)

edge_labels = nx.get_edge_attributes(rg, "score")
nx.draw_networkx_edge_labels(rg, pos, edge_labels=edge_labels)

plt.title("Roommate Compatibility Network")
plt.axis("off")
plt.savefig("roommate_network.png", bbox_inches="tight", dpi=300)
plt.show()
