CS50 AI - Maze Solver

A Python maze-solving project inspired by CS50’s Introduction to Artificial Intelligence with Python.

This project implements two classic graph search algorithms, Depth-First Search (DFS) and Breadth-First Search (BFS), to find a path from the start position to the goal in a maze.

Project Overview

The maze is represented as a 2D grid.

* S: Start position
* G: Goal position
* #: Wall
* Space: Walkable cell

The solver explores the maze and attempts to find a valid path from the start to the goal.

Implemented Algorithms

1. Depth-First Search (DFS)

DFS explores one direction as deeply as possible before backtracking.

* Uses a Stack (LIFO).
* Explores deeper paths first.
* Does not guarantee the shortest path.

2. Breadth-First Search (BFS)

BFS explores neighboring positions level by level.

* Uses a Queue (FIFO).
* Explores closer positions before farther ones.
* Guarantees the shortest path when every move has the same cost.

Features

* Maze representation using a 2D grid.
* Node-based search structure.
* Stack and Queue frontier implementations.
* DFS and BFS pathfinding.
* Explored-state tracking.
* Path reconstruction using parent nodes.
* Maze visualization with Python Pillow.
* Different colors for walls, explored cells, solution path, start and goal.

Project Structure

CS50-AI-Maze-Solver/
│
├── maze.py
├── mazes/
│   ├── maze1.txt
│   └── maze2.txt
│
├── images/
│   ├── dfs.png
│   └── bfs.png
│
├── README.md
├── requirements.txt
└── .gitignore

Requirements

* Python 3
* Pillow

Install the dependency:

pip install -r requirements.txt

Usage

Run the maze solver:

python maze.py

If your program accepts a maze file as a command-line argument, use:

python maze.py mazes/maze1.txt

Choose DFS or BFS according to the functions implemented in your program.

Visualization

The project uses Pillow to generate maze images.

Color legend:

Color	Meaning
BLACK	Wall
Orange	Explored Cells
Yellow	Final Solution Path
Red	Start
Green	Goal
White	Unexplored Walkable Cells

What I Learned

Through this project, I practiced:

* Graph representation and search.
* Stack and Queue data structures.
* Depth-First Search.
* Breadth-First Search.
* Node and parent relationships.
* Path reconstruction.
* Python object-oriented programming.
* Basic image processing with Pillow.

Learning Source

Inspired by CS50’s Introduction to Artificial Intelligence with Python.

This repository contains my own learning implementation and project extensions.