# Royal Game of Ur – console game in Python

The *Royal Game of Ur* is a two-player race game that is about 4,500 years old. I implemented it in Python as an individual project in the Software Engineering course (B.Eng. Automation Engineering, TH Wildau, 2024), following an iterative waterfall model.

```
+---+---+       +---+---+---+---+
| 3 | * |Z:0 A:5|   |   | 1 | * |
+---+---+---+---+---+---+---+---+
|   |   | 4 |   | 2 |   | 2 |   |
+---+---+---+---+---+---+---+---+
|   | * |Z:0 A:4|   | 1 |   | * |
+---+---+       +---+---+---+---+

   _         _         _         _   
  /*\       / \       /*\       /*\  
 /   \     /   \     /   \     /   \ 
/*____\   /*____\   /*____\   /____*\
```
*Board with figures of both players and the four tetrahedral dice (a marked tip counts as one).*

## Features

- Two modes: two players, or one player against the computer
- The computer opponent collects all legal moves for the current roll and picks one at random
- Rules: four binary dice (0–4 steps), shared middle row where figures can be knocked out, safe rosette fields with an extra roll, exact roll needed to bear off
- Object-oriented structure with the classes `Spiel` (game), `Spieler` (player), `Wuerfel` (dice) and `Spielfeld` (board), private attributes and properties

## Development process

Planning (requirements, Gantt chart) → definition (UML use-case diagram, specification) → design (activity and class diagrams, plain-language algorithm in [docs/Theoretisches_Konstrukt.pdf](docs/Theoretisches_Konstrukt.pdf)) → implementation as a procedural prototype → refactoring into classes → updating the UML diagrams to match the final code.

Full documentation (German): [docs/Dokumentation.pdf](docs/Dokumentation.pdf)

## Run

```
pip install -r requirements.txt
python ur.py
```

The game texts are in German.
