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

## Student Information

**Student:** Natalia Merchan Polania

**Academic program:** Systems Engineering

**Course:** Programming (213023)

**University:** Universidad Nacional Abierta y a Distancia (UNAD)

**Project:** Software FJ – Customer, Services and Reservations Management System

**Submission modality:** Individual submission (late submission opportunity).

## Use of artificial intelligence
Artificial intelligence tools were used as support during the planning, development, documentation and review of this project. They assisted with code explanations, troubleshooting and improvements to the graphical interface.

The student reviewed the implementation, executed functional tests and verified the application's behavior. The final responsibility for the submitted project and understanding of its functionality belongs to the student.

