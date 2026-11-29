# Software FJ

**Customer, Services and Reservations Management System**  
UNAD – Programming (213023), Phase 4

## Project Description

Software FJ is a Python application designed to manage clients, services and reservations without using a database. It demonstrates object-oriented programming principles such as abstraction, inheritance, polymorphism, encapsulation, data validation and robust exception handling.

## Requirements

- Python 3.10 or later.
- Tkinter (included with most standard Python installations).

## Project Files

- `main.py`: Main application, domain classes, automated simulations and Tkinter graphical interface.
- `README.md`: Project documentation and execution instructions.
- `.gitignore`: Configuration file for Git.
- `software_fj.log`: Automatically generated file containing application events and errors.

## Run the Application

1. Clone or download this repository.
2. Open the project folder in Visual Studio Code.
3. Open a terminal inside the project folder.
4. Execute the following command:

```bash
python main.py
```

On Windows, if the previous command does not work, use:

```bash
py main.py
```

The application first executes 12 automated simulations, including valid and invalid operations. After the simulations, the Tkinter graphical interface opens.

## Graphical Interface

The graphical interface is developed using Tkinter and is entirely in English. It includes three main sections:

- **Clients:** Register and display client information.
- **Services:** Display the three specialized services offered by Software FJ.
- **Reservations:** Create, confirm and cancel reservations.

## Exception Handling and Logs

The project implements custom exceptions and different exception handling structures, including:

- `try/except`
- `try/except/else`
- `try/except/finally`
- Exception chaining using `raise ... from ...`.

All relevant events and errors are recorded in the `software_fj.log` file. These mechanisms help maintain application stability and allow operations to continue when errors occur.

## Object-Oriented Design

The application includes the following classes:

- `Entity`: Abstract base class representing general system entities.
- `Client`: Encapsulates client information and implements data validation.
- `Service`: Abstract class defining the general structure of services and cost calculation.
- `RoomReservation`: Specialized service for meeting room reservations.
- `EquipmentRental`: Specialized service for equipment rental.
- `SpecializedConsulting`: Specialized service for consulting sessions.
- `Reservation`: Integrates clients, services, duration, status, confirmation and cancellation.
- `SoftwareFJ`: Manages clients, services and reservations using internal lists.

## Student Information

**Student:** Natalia Merchan Polania

**Academic Program:** Systems Engineering

**Course:** Programming (213023)

**University:** Universidad Nacional Abierta y a Distancia (UNAD)

**Project:** Software FJ – Customer, Services and Reservations Management System

**Submission Modality:** Individual submission under the late submission opportunity.

## Use of Artificial Intelligence

Artificial intelligence tools were used as support during the planning, development, documentation and review of this project. They assisted with code explanations, troubleshooting and improvements to the graphical interface.

The student reviewed the implementation, executed functional tests and verified the application's behavior. The student is responsible for the submitted project and for understanding its functionality.

