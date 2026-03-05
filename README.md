# Roommate Compatibility Network
This project models roommate compatibility using a graph-based approach. 
Each person is represented as a node in the network, and edges connect people who 
share similar living preferences.

Compatibility is determined based on three attributes:
* Noise preference (quiet or loud)
* Daily schedule (morning or night)
* Cleanliness (clean or dirty)

Each matching preference contributes one point to a compatibility score 
ranging from 0–3.

## How it Works
1. Each person is added to the graph with their preferences.
2. A compatibility score is calculated between every pair of people.
3. If the score meets a minimum threshold, an edge is created between them.
4. The network is visualized using NetworkX and Matplotlib.

## Visualization
The graph below shows roommate compatibility connections. Edges are labeled with the compatibility score.
![Roommate Compatibility Network](roommate_network.png)

## Technologies Used
* Python
* NetworkX
* Matplotlib

## Key Idea
Using graph structures makes it easy to represent and analyze relationships
between individuals, making this approach useful for problems like roommate
matching, social networks, or recommendation systems.
