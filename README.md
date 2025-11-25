# Group 7's Hospital AI Project
This project was created to help a robot nurse find its way quickly and efficiently between wards using either the A* or Dijsktra algorithms. 

To run this project, simply download the files and run the command.
```
python FindPath.py files/inputfile_v1.txt maze1.txt
```
To change the algorithm, start position, and delivery locations, open the inputfile.txt and change the values after the colon. **The program will not work if the statements before the colon or the colon itself is removed.**

```
Delivery algorithm: Dijkstra
Start location: Admissions
Delivery locations: Hematology,ICU,Oncology
```

## Program running
### A* algorithm
![A* maze](https://github.com/SJUCS/ai-final-project-team7/blob/main/pictures/Astarmaze.png)

![A* output](https://github.com/SJUCS/ai-final-project-team7/blob/main/pictures/astaroutput.png)

**Description**: The program first find the algoritm selected, finds the start position, then reads and reorders the different delivery locations. In the case of this file, it was ordered as Admissions, Oncology, Hematology. The algorithm then finds the route to the first location, sets that to the current location and repeats the process until the program completes all locations. Since it has its start location inside the list, it will go there first at all times, even if the priority is lower, as can be seen with Admissions.

### Dijkstra's Algorithm
![Dijkstra's maze](https://github.com/SJUCS/ai-final-project-team7/blob/main/pictures/Dijkstrasmaze.png)

![Dijstra's output](https://github.com/SJUCS/ai-final-project-team7/blob/main/pictures/dijkstrasoutput.png)

**Description**: The program first find the algoritm selected, finds the start position, then reads and reorders the different delivery locations. In the case of this file, it was ordered as ICU, Oncology, Hematology. The algorithm then finds the route to the first location, sets that to the current location and repeats the process until the program completes all locations.

### Example of a Failed path find
![Failed maze](https://github.com/SJUCS/ai-final-project-team7/blob/main/pictures/failmaze.png)

![Failed output](https://github.com/SJUCS/ai-final-project-team7/blob/main/pictures/failmazeoutput.png)

**Description**: A* algoritm was selected, and the program successfully found its way to the first location, but was blocked from getting to Oncology from the ICU. As a result, it moves on to the next location, Hematology, and attempts to get there, which it does successfully. 

## A brief summery of what each team member has worked on since the beginning of the project
Each member did about 1/3rd of the work
### Emily 
- Created the 30x30 and 49x49 map
- Created a priority dictionary of different
- Programmed the Dijsktra algorithm

### Ethan
- Created AStar_Alg.py
- Created Dijsktra_Alg.pay
- Programmed the A* algorithm

### Paul
- Created FindPath.py
- Created File reading and string cleanup function
- Created priority sorting to get wards in order
- Created and programmed GUI component



