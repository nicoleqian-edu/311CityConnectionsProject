# 311 City Connections Project

## Description:
In this project, we are trying to find the best way to fully connect a city with cables, so that every road has Internet service. Here, "best" means finding algorithms that are both time and space efficient for computation. The city is represented in a file that contains information on the network of roads, where nodes are intersections connecting all of their roads, and the edges are the roads between intersections. Each edge will also have a weight that represents the distance between vertices. 

Boiled down, we are trying to use different algorithms the find minimum spanning trees (MSTs) in a given graph. For our project, we have chosen to use Prim's and Kruskal's algorithms.

## Usage:

**Command to run using the Prim algorithm:**

python3 prim_main.py [input_file] [output_file]


**Command to run using the Kruskal algorithm:**

python3 kruskal_main.py [input_file] [output_file]
