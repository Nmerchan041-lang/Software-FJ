# Software FJ
**Customer, Services and Reservations Management System**  
UNAD – Programming (213023), Phase 4

## Project description
Software FJ is an educational Python application to manage clients, services and reservations without a database. It demonstrates abstraction, inheritance, polymorphism, encapsulation, validation and robust exception handling.

## Requirements
- Python 3.10 or later
- Tkinter (included with most standard Python installations)

## Project files
- `main.py`: application, domain classes, simulations and Tkinter interface.
- `software_fj.log`: generated automatically when the program runs.

## Run the application
1. Download or clone this repository.
2. Open the project folder in Visual Studio Code.
3. Open a terminal in that folder.
4. Run:

```bash
python main.py
```

On Windows, if `python` is not recognized, try:

```bash
py main.py
```

The program first runs 12 automated simulations and then opens the graphical interface. If the computer does not have a graphical desktop available, the simulation results are still printed in the terminal.

## Interface
The graphical interface is in English and includes:
- Clients: register and list clients.
- Services: view the three specialized services.
- Reservations: create, confirm and cancel reservations.

## Exception handling and logs
The project includes custom exceptions, `try/except`, `try/except/else`, `try/except/finally`, exception chaining using `raise ... from ...`, and logging to `software_fj.log`. Errors are handled so that a failed operation does not intentionally terminate the application.

## Object-oriented design
- `Entity`: abstract base class.
- `Client`: encapsulated client information and validation.
- `Service`: abstract service class and flexible `calculate_cost` method.
- `RoomReservation`, `EquipmentRental`, `SpecializedConsulting`: specialized services.
- `Reservation`: client/service relationship, duration, status, confirmation and cancellation.
- `SoftwareFJ`: in-memory lists and application operations.

## Team members
Update this section with the actual names and identification details required by your course:
- Student 1:
- Student 2:
- Student 3:
- Student 4:
- Student 5:

## Use of artificial intelligence
Update this declaration to accurately describe your process. Example:  
"An AI assistant was used as support for planning, reviewing and explaining parts of the code. The student reviewed, tested and adapted the final implementation and is responsible for understanding and presenting the submitted work."

## Important
This is a starting implementation. Before submission, run it on your own computer, review the code, personalize the documentation, and ensure the GitHub repository contains the exact version you submit.
