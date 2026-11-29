"""
Software FJ - Customer, Services and Reservations Management System
Course: Programming (213023) - UNAD
Educational project using object-oriented programming and exception handling.
"""

from abc import ABC, abstractmethod
from datetime import datetime
import logging
import re
import tkinter as tk
from tkinter import ttk, messagebox


# ---------------------------- Logging setup ----------------------------
logging.basicConfig(
    filename="software_fj.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)
logger = logging.getLogger("SoftwareFJ")


# ------------------------- Custom exceptions ---------------------------
class SoftwareFJError(Exception):
    """Base exception for errors handled by Software FJ."""


class ValidationError(SoftwareFJError):
    """Raised when user-provided information is invalid."""


class DuplicateClientError(SoftwareFJError):
    """Raised when a client with the same email already exists."""


class ServiceUnavailableError(SoftwareFJError):
    """Raised when a service cannot be used."""


class ReservationError(SoftwareFJError):
    """Raised when a reservation operation is invalid."""


# --------------------------- Domain classes ----------------------------
class Entity(ABC):
    """Abstract representation of an entity in the system."""

    def __init__(self, entity_id):
        if not str(entity_id).strip():
            raise ValidationError("The entity ID cannot be empty.")
        self._entity_id = str(entity_id)

    @property
    def entity_id(self):
        return self._entity_id

    @abstractmethod
    def describe(self):
        """Return a human-readable description."""


class Client(Entity):
    """Client with encapsulated personal data and strict validation."""

    def __init__(self, client_id, name, email, phone):
        super().__init__(client_id)
        self.name = name
        self.email = email
        self.phone = phone

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or len(value.strip()) < 2:
            raise ValidationError("Name must contain at least 2 characters.")
        self.__name = value.strip()

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value):
        if not isinstance(value, str) or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value.strip()):
            raise ValidationError("Please enter a valid email address.")
        self.__email = value.strip().lower()

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value):
        digits = re.sub(r"\D", "", str(value))
        if len(digits) < 7 or len(digits) > 15:
            raise ValidationError("Phone must contain between 7 and 15 digits.")
        self.__phone = digits

    def describe(self):
        return f"{self.name} | {self.email} | {self.phone}"


class Service(ABC):
    """Abstract service. Subclasses implement price and parameter validation."""

    def __init__(self, service_id, name, base_price):
        if not str(service_id).strip():
            raise ValidationError("Service ID cannot be empty.")
        if not isinstance(base_price, (int, float)) or base_price <= 0:
            raise ValidationError("Base price must be greater than zero.")
        self.service_id = str(service_id)
        self.name = name
        self.base_price = float(base_price)
        self.available = True

    @abstractmethod
    def validate_parameters(self, quantity):
        pass

    @abstractmethod
    def describe(self):
        pass

    def calculate_cost(self, *args, tax_rate=0.19, discount=0):
        """
        Overloaded-style method:
        calculate_cost(quantity)
        calculate_cost(quantity, tax_rate)
        calculate_cost(quantity, tax_rate, discount)
        """
        if len(args) not in (1, 2, 3):
            raise ValidationError("Use calculate_cost(quantity[, tax_rate[, discount]]).")
        quantity = args[0]
        if len(args) >= 2:
            tax_rate = args[1]
        if len(args) == 3:
            discount = args[2]
        self.validate_parameters(quantity)
        if not 0 <= float(tax_rate) <= 1:
            raise ValidationError("Tax rate must be between 0 and 1.")
        if not 0 <= float(discount) <= 1:
            raise ValidationError("Discount must be between 0 and 1.")
        subtotal = self.base_price * quantity
        discounted = subtotal * (1 - float(discount))
        return round(discounted * (1 + float(tax_rate)), 2)


class RoomReservation(Service):
    def validate_parameters(self, quantity):
        if not isinstance(quantity, int) or quantity < 1 or quantity > 12:
            raise ValidationError("Room reservation duration must be 1 to 12 hours.")
        if not self.available:
            raise ServiceUnavailableError("The room is currently unavailable.")

    def describe(self):
        return f"Room reservation: {self.name} (hourly)"


class EquipmentRental(Service):
    def validate_parameters(self, quantity):
        if not isinstance(quantity, int) or quantity < 1 or quantity > 10:
            raise ValidationError("Equipment rental quantity must be 1 to 10 days.")
        if not self.available:
            raise ServiceUnavailableError("The equipment is currently unavailable.")

    def describe(self):
        return f"Equipment rental: {self.name} (daily)"


class SpecializedConsulting(Service):
    def validate_parameters(self, quantity):
        if not isinstance(quantity, int) or quantity < 1 or quantity > 8:
            raise ValidationError("Consulting sessions must be between 1 and 8.")
        if not self.available:
            raise ServiceUnavailableError("The consulting service is unavailable.")

    def describe(self):
        return f"Specialized consulting: {self.name} (per session)"


class Reservation(Entity):
    """Reservation integrating a client, a service, duration and status."""

    def __init__(self, reservation_id, client, service, duration):
        super().__init__(reservation_id)
        if not isinstance(client, Client):
            raise ValidationError("A valid Client object is required.")
        if not isinstance(service, Service):
            raise ValidationError("A valid Service object is required.")
        service.validate_parameters(duration)
        self.client = client
        self.service = service
        self.duration = duration
        self.status = "Pending"
        self.total = service.calculate_cost(duration)

    def confirm(self):
        if self.status != "Pending":
            raise ReservationError("Only pending reservations can be confirmed.")
        self.status = "Confirmed"
        logger.info("Reservation %s confirmed.", self.entity_id)

    def cancel(self):
        if self.status == "Cancelled":
            raise ReservationError("Reservation is already cancelled.")
        self.status = "Cancelled"
        logger.info("Reservation %s cancelled.", self.entity_id)

    def describe(self):
        return (f"Reservation {self.entity_id} | {self.client.name} | "
                f"{self.service.name} | {self.duration} | {self.status} | "
                f"${self.total:,.2f}")


# --------------------------- Application logic -------------------------
class SoftwareFJ:
    def __init__(self):
        self.clients = []
        self.services = [
            RoomReservation("S001", "Meeting Room", 50000),
            EquipmentRental("S002", "Projector", 35000),
            SpecializedConsulting("S003", "IT Consulting", 80000),
        ]
        self.reservations = []

    def register_client(self, client):
        if not isinstance(client, Client):
            raise ValidationError("Invalid client object.")
        if any(c.email == client.email for c in self.clients):
            raise DuplicateClientError(f"Email already registered: {client.email}")
        self.clients.append(client)
        logger.info("Client registered: %s", client.email)
        return client

    def create_reservation(self, client, service, duration):
        # Chained exception: preserve the original cause for diagnostics.
        try:
            reservation = Reservation(f"R{len(self.reservations)+1:03}", client, service, duration)
        except (ValidationError, ServiceUnavailableError) as exc:
            logger.exception("Could not create reservation.")
            raise ReservationError("Reservation could not be created.") from exc
        self.reservations.append(reservation)
        logger.info("Reservation created: %s", reservation.entity_id)
        return reservation


def run_simulations():
    """Run at least 10 valid and invalid operations without stopping the program."""
    app = SoftwareFJ()
    print("\n=== SOFTWARE FJ - AUTOMATED SIMULATIONS ===")

    def attempt(label, operation):
        try:
            operation()
        except Exception as error:
            logger.exception("Simulation failed: %s", label)
            print(f"[EXPECTED/CONTROLLED ERROR] {label}: {error}")
        else:
            print(f"[SUCCESS] {label}")
        finally:
            print(f"[FINISHED] {label}")

    attempt("1. Register valid client",
            lambda: app.register_client(Client("C001", "Ana Torres", "ana@example.com", "3001234567")))
    attempt("2. Register second valid client",
            lambda: app.register_client(Client("C002", "Luis Perez", "luis@example.com", "3111234567")))
    attempt("3. Reject invalid email",
            lambda: Client("C003", "Maria Lopez", "email-invalid", "3001234567"))
    attempt("4. Reject invalid phone",
            lambda: Client("C004", "Pedro Diaz", "pedro@example.com", "123"))
    attempt("5. Reject duplicate email",
            lambda: app.register_client(Client("C005", "Ana Duplicate", "ana@example.com", "3007654321")))
    attempt("6. Describe room service",
            lambda: print(app.services[0].describe()))
    attempt("7. Calculate equipment cost",
            lambda: print(f"Cost: ${app.services[1].calculate_cost(2, 0.19):,.2f}"))
    attempt("8. Reject invalid service duration",
            lambda: app.services[0].calculate_cost(0))
    attempt("9. Create valid reservation",
            lambda: app.create_reservation(app.clients[0], app.services[0], 2))
    attempt("10. Confirm reservation",
            lambda: app.reservations[0].confirm())
    attempt("11. Reject invalid reservation duration",
            lambda: app.create_reservation(app.clients[0], app.services[1], 99))
    attempt("12. Cancel reservation",
            lambda: app.reservations[0].cancel())

    print(f"\nSimulation completed. Clients: {len(app.clients)} | "
          f"Reservations: {len(app.reservations)}")
    print("Check software_fj.log for event and error records.\n")


# ------------------------------ Tkinter UI ------------------------------
class SoftwareFJApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Software FJ - Management System")
        self.root.geometry("900x620")
        self.root.minsize(760, 520)
        self.system = SoftwareFJ()
        self._build_ui()
        self._refresh_all()

    def _build_ui(self):
        header = ttk.Frame(self.root, padding=14)
        header.pack(fill="x")
        ttk.Label(header, text="SOFTWARE FJ", font=("Segoe UI", 20, "bold")).pack(anchor="w")
        ttk.Label(header, text="Customer, Services and Reservations Management",
                  font=("Segoe UI", 10)).pack(anchor="w")

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True, padx=12, pady=8)

        self.clients_tab = ttk.Frame(self.tabs, padding=12)
        self.reservations_tab = ttk.Frame(self.tabs, padding=12)
        self.services_tab = ttk.Frame(self.tabs, padding=12)
        self.tabs.add(self.clients_tab, text="Clients")
        self.tabs.add(self.services_tab, text="Services")
        self.tabs.add(self.reservations_tab, text="Reservations")

        self._build_clients_tab()
        self._build_services_tab()
        self._build_reservations_tab()

        footer = ttk.Label(self.root, text="Software FJ | Python OOP and Exception Handling",
                           anchor="center", padding=6)
        footer.pack(fill="x")

    def _build_clients_tab(self):
        form = ttk.LabelFrame(self.clients_tab, text="Register client", padding=10)
        form.pack(fill="x")
        self.client_name = tk.StringVar()
        self.client_email = tk.StringVar()
        self.client_phone = tk.StringVar()
        fields = [("Name", self.client_name), ("Email", self.client_email), ("Phone", self.client_phone)]
        for col, (label, variable) in enumerate(fields):
            ttk.Label(form, text=label).grid(row=0, column=col, sticky="w", padx=5)
            ttk.Entry(form, textvariable=variable, width=28).grid(row=1, column=col, padx=5, pady=5, sticky="ew")
        ttk.Button(form, text="Add Client", command=self.add_client).grid(row=1, column=3, padx=8)
        form.columnconfigure((0, 1, 2), weight=1)

        self.clients_tree = ttk.Treeview(self.clients_tab, columns=("id", "name", "email", "phone"),
                                         show="headings", height=12)
        for col, width in (("id", 80), ("name", 180), ("email", 230), ("phone", 130)):
            self.clients_tree.heading(col, text=col.title())
            self.clients_tree.column(col, width=width)
        self.clients_tree.pack(fill="both", expand=True, pady=12)

    def _build_services_tab(self):
        ttk.Label(self.services_tab, text="Available services", font=("Segoe UI", 12, "bold")).pack(anchor="w")
        self.services_tree = ttk.Treeview(self.services_tab, columns=("id", "service", "price", "type"),
                                          show="headings", height=14)
        for col, width in (("id", 90), ("service", 240), ("price", 140), ("type", 220)):
            self.services_tree.heading(col, text=col.title())
            self.services_tree.column(col, width=width)
        self.services_tree.pack(fill="both", expand=True, pady=12)

    def _build_reservations_tab(self):
        form = ttk.LabelFrame(self.reservations_tab, text="Create reservation", padding=10)
        form.pack(fill="x")
        self.res_client = tk.StringVar()
        self.res_service = tk.StringVar()
        self.res_duration = tk.StringVar(value="1")
        ttk.Label(form, text="Client").grid(row=0, column=0, sticky="w", padx=5)
        self.client_combo = ttk.Combobox(form, textvariable=self.res_client, state="readonly", width=28)
        self.client_combo.grid(row=1, column=0, padx=5, pady=5)
        ttk.Label(form, text="Service").grid(row=0, column=1, sticky="w", padx=5)
        self.service_combo = ttk.Combobox(form, textvariable=self.res_service, state="readonly", width=28)
        self.service_combo.grid(row=1, column=1, padx=5, pady=5)
        ttk.Label(form, text="Duration (hours/days/sessions)").grid(row=0, column=2, sticky="w", padx=5)
        ttk.Entry(form, textvariable=self.res_duration, width=12).grid(row=1, column=2, padx=5, pady=5)
        ttk.Button(form, text="Create Reservation", command=self.add_reservation).grid(row=1, column=3, padx=8)

        actions = ttk.Frame(self.reservations_tab)
        actions.pack(fill="x", pady=5)
        ttk.Button(actions, text="Confirm selected", command=self.confirm_reservation).pack(side="left", padx=4)
        ttk.Button(actions, text="Cancel selected", command=self.cancel_reservation).pack(side="left", padx=4)

        self.res_tree = ttk.Treeview(self.reservations_tab,
            columns=("id", "client", "service", "duration", "status", "total"),
            show="headings", height=10)
        widths = (75, 130, 150, 90, 100, 120)
        for col, width in zip(("id", "client", "service", "duration", "status", "total"), widths):
            self.res_tree.heading(col, text=col.title())
            self.res_tree.column(col, width=width)
        self.res_tree.pack(fill="both", expand=True, pady=8)

    def _refresh_all(self):
        for tree in (self.clients_tree, self.services_tree, self.res_tree):
            for item in tree.get_children():
                tree.delete(item)
        for client in self.system.clients:
            self.clients_tree.insert("", "end", values=(client.entity_id, client.name, client.email, client.phone))
        for service in self.system.services:
            self.services_tree.insert("", "end", values=(
                service.service_id, service.name, f"${service.base_price:,.2f}", service.describe()))
        for reservation in self.system.reservations:
            self.res_tree.insert("", "end", iid=reservation.entity_id, values=(
                reservation.entity_id, reservation.client.name, reservation.service.name,
                reservation.duration, reservation.status, f"${reservation.total:,.2f}"))
        self.client_combo["values"] = [f"{c.entity_id} - {c.name}" for c in self.system.clients]
        self.service_combo["values"] = [f"{s.service_id} - {s.name}" for s in self.system.services]

    def add_client(self):
        try:
            client = Client(f"C{len(self.system.clients)+1:03}", self.client_name.get(),
                            self.client_email.get(), self.client_phone.get())
            self.system.register_client(client)
        except SoftwareFJError as error:
            logger.exception("Client registration failed.")
            messagebox.showerror("Client error", str(error))
        except Exception as error:
            logger.exception("Unexpected client registration error.")
            messagebox.showerror("Unexpected error", f"The operation failed safely: {error}")
        else:
            messagebox.showinfo("Success", "Client registered successfully.")
            self.client_name.set("")
            self.client_email.set("")
            self.client_phone.set("")
            self._refresh_all()
        finally:
            logger.info("Client registration form processed.")

    def add_reservation(self):
        try:
            client_id = self.res_client.get().split(" - ")[0]
            service_id = self.res_service.get().split(" - ")[0]
            client = next(c for c in self.system.clients if c.entity_id == client_id)
            service = next(s for s in self.system.services if s.service_id == service_id)
            duration = int(self.res_duration.get())
            reservation = self.system.create_reservation(client, service, duration)
        except (StopIteration, ValueError) as error:
            logger.exception("Invalid reservation form data.")
            messagebox.showerror("Reservation error", "Select a client and service and enter a whole-number duration.")
        except SoftwareFJError as error:
            logger.exception("Reservation creation failed.")
            messagebox.showerror("Reservation error", str(error))
        except Exception as error:
            logger.exception("Unexpected reservation error.")
            messagebox.showerror("Unexpected error", f"The operation failed safely: {error}")
        else:
            messagebox.showinfo("Success", f"Reservation {reservation.entity_id} created.")
            self._refresh_all()
        finally:
            logger.info("Reservation creation form processed.")

    def _selected_reservation(self):
        selected = self.res_tree.selection()
        if not selected:
            raise ReservationError("Please select a reservation first.")
        return next(r for r in self.system.reservations if r.entity_id == selected[0])

    def confirm_reservation(self):
        try:
            self._selected_reservation().confirm()
        except SoftwareFJError as error:
            logger.exception("Reservation confirmation failed.")
            messagebox.showerror("Action error", str(error))
        else:
            messagebox.showinfo("Success", "Reservation confirmed.")
        finally:
            self._refresh_all()

    def cancel_reservation(self):
        try:
            self._selected_reservation().cancel()
        except SoftwareFJError as error:
            logger.exception("Reservation cancellation failed.")
            messagebox.showerror("Action error", str(error))
        else:
            messagebox.showinfo("Success", "Reservation cancelled.")
        finally:
            self._refresh_all()


if __name__ == "__main__":
    run_simulations()
    try:
        root = tk.Tk()
        app = SoftwareFJApp(root)
        root.mainloop()
    except tk.TclError as error:
        logger.exception("Graphical interface could not start.")
        print(f"GUI could not start in this environment: {error}")
