import tkinter as tk
from tkinter import ttk


class VCMSPrototypeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PawVet Veterinary Centre - VCMS Prototype")
        self.root.geometry("820x560")
        self.root.configure(bg="#F4F6F9")

        # Header Banner
        header = tk.Frame(self.root, bg="#1E3A5F", height=60)
        header.pack(fill="x")
        tk.Label(
            header,
            text="PawVet Veterinary Centre — Veterinary Clinic Management System (VCMS)",
            fg="white",
            bg="#1E3A5F",
            font=("Segoe UI", 13, "bold"),
        ).pack(pady=15)

        # Notebook (Tabs for Three Main Tasks)
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=15, pady=15)

        self.tab_registration = ttk.Frame(notebook)
        self.tab_appointments = ttk.Frame(notebook)
        self.tab_billing = ttk.Frame(notebook)

        notebook.add(self.tab_registration, text="  1. Pet & Owner Registration  ")
        notebook.add(self.tab_appointments, text="  2. Appointment & Emergency  ")
        notebook.add(self.tab_billing, text="  3. Billing & Payment  ")

        self.build_registration_tab()
        self.build_appointments_tab()
        self.build_billing_tab()

    # ---------------------------------------------------------
    # MODULE 1: Pet and Owner Registration
    # ---------------------------------------------------------
    def build_registration_tab(self):
        container = ttk.Frame(self.tab_registration, padding=15)
        container.pack(fill="both", expand=True)

        # Owner Frame
        owner_frame = ttk.LabelFrame(container, text="Owner Information", padding=10)
        owner_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10), pady=5)

        ttk.Label(owner_frame, text="Owner ID:").grid(row=0, column=0, sticky="w", pady=4)
        ttk.Entry(owner_frame, width=25).grid(row=0, column=1, pady=4)

        ttk.Label(owner_frame, text="Owner Name:").grid(row=1, column=0, sticky="w", pady=4)
        ttk.Entry(owner_frame, width=25).grid(row=1, column=1, pady=4)

        ttk.Label(owner_frame, text="Contact Number:").grid(row=2, column=0, sticky="w", pady=4)
        ttk.Entry(owner_frame, width=25).grid(row=2, column=1, pady=4)

        ttk.Label(owner_frame, text="Membership Status:").grid(row=3, column=0, sticky="w", pady=4)
        member_cb = ttk.Combobox(owner_frame, values=["Member (10% Discount)", "Non-Member"], width=22)
        member_cb.current(0)
        member_cb.grid(row=3, column=1, pady=4)

        # Pet Frame
        pet_frame = ttk.LabelFrame(container, text="Pet Information", padding=10)
        pet_frame.grid(row=0, column=1, sticky="nsew", pady=5)

        ttk.Label(pet_frame, text="Pet ID:").grid(row=0, column=0, sticky="w", pady=4)
        ttk.Entry(pet_frame, width=25).grid(row=0, column=1, pady=4)

        ttk.Label(pet_frame, text="Pet Name:").grid(row=1, column=0, sticky="w", pady=4)
        ttk.Entry(pet_frame, width=25).grid(row=1, column=1, pady=4)

        ttk.Label(pet_frame, text="Species:").grid(row=2, column=0, sticky="w", pady=4)
        ttk.Entry(pet_frame, width=25).grid(row=2, column=1, pady=4)

        ttk.Label(pet_frame, text="Age (Years):").grid(row=3, column=0, sticky="w", pady=4)
        ttk.Entry(pet_frame, width=25).grid(row=3, column=1, pady=4)

        ttk.Label(pet_frame, text="Medical History:").grid(row=4, column=0, sticky="w", pady=4)
        ttk.Entry(pet_frame, width=25).grid(row=4, column=1, pady=4)

        # Action Buttons
        btn_frame = ttk.Frame(container)
        btn_frame.grid(row=1, column=0, columnspan=2, pady=12)
        ttk.Button(btn_frame, text="Register Owner & Pet").pack(side="left", padx=6)
        ttk.Button(btn_frame, text="Search Record").pack(side="left", padx=6)
        ttk.Button(btn_frame, text="Update Record").pack(side="left", padx=6)

        # Records Preview Table
        cols = ("Owner ID", "Owner Name", "Membership", "Pet ID", "Pet Name", "Species")
        tree = ttk.Treeview(container, columns=cols, show="headings", height=6)
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        tree.insert("", "end", values=("OWN-104", "Daniel Lim", "Member", "PET-209", "Max", "Dog"))
        tree.insert("", "end", values=("OWN-105", "Siti Aminah", "Non-Member", "PET-115", "Luna", "Cat"))
        tree.grid(row=2, column=0, columnspan=2, sticky="nsew", pady=5)

    # ---------------------------------------------------------
    # MODULE 2: Appointment Scheduling and Emergency Management
    # ---------------------------------------------------------
    def build_appointments_tab(self):
        container = ttk.Frame(self.tab_appointments, padding=15)
        container.pack(fill="both", expand=True)

        form = ttk.LabelFrame(container, text="Schedule Appointment / Emergency Walk-In", padding=10)
        form.pack(fill="x", pady=5)

        ttk.Label(form, text="Pet ID:").grid(row=0, column=0, sticky="w", padx=5, pady=4)
        ttk.Entry(form, width=18).grid(row=0, column=1, padx=5, pady=4)

        ttk.Label(form, text="Veterinarian:").grid(row=0, column=2, sticky="w", padx=5, pady=4)
        vet_cb = ttk.Combobox(form, values=["Dr. Sarah", "Dr. Kevin", "Dr. Mei Ling"], width=18)
        vet_cb.current(1)
        vet_cb.grid(row=0, column=3, padx=5, pady=4)

        ttk.Label(form, text="Date (YYYY-MM-DD):").grid(row=1, column=0, sticky="w", padx=5, pady=4)
        ttk.Entry(form, width=18).grid(row=1, column=1, padx=5, pady=4)

        ttk.Label(form, text="Time Slot (30 mins):").grid(row=1, column=2, sticky="w", padx=5, pady=4)
        slot_cb = ttk.Combobox(form, values=["09:00 - 09:30", "09:30 - 10:00", "10:00 - 10:30"], width=18)
        slot_cb.current(1)
        slot_cb.grid(row=1, column=3, padx=5, pady=4)

        ttk.Label(form, text="Service Type:").grid(row=2, column=0, sticky="w", padx=5, pady=4)
        srv_cb = ttk.Combobox(
            form,
            values=[
                "General Consultation (RM 50.00)",
                "Vaccination (RM 60.00)",
                "Minor Treatment (RM 100.00)",
                "Emergency Walk-In (+RM 80.00)",
                "Follow-up Consultation (RM 30.00)",
            ],
            width=26,
        )
        srv_cb.current(1)
        srv_cb.grid(row=2, column=1, columnspan=2, sticky="w", padx=5, pady=4)

        btn_row = ttk.Frame(form)
        btn_row.grid(row=3, column=0, columnspan=4, pady=8)
        ttk.Button(btn_row, text="Book Normal Appointment").pack(side="left", padx=5)
        ttk.Button(btn_row, text="Log Emergency Walk-In (High Priority)").pack(side="left", padx=5)
        ttk.Button(btn_row, text="Reschedule / Cancel").pack(side="left", padx=5)

        # Queue Table
        q_frame = ttk.LabelFrame(container, text="Active Patient Queue (Emergency Prioritised)", padding=10)
        q_frame.pack(fill="both", expand=True, pady=8)

        cols = ("Queue #", "Priority", "Pet ID", "Veterinarian", "Time Slot", "Status")
        q_tree = ttk.Treeview(q_frame, columns=cols, show="headings", height=6)
        for col in cols:
            q_tree.heading(col, text=col)
            q_tree.column(col, width=115)
        q_tree.insert("", "end", values=("1", "EMERGENCY", "PET-115", "Dr. Kevin", "Walk-In", "In Treatment"))
        q_tree.insert("", "end", values=("2", "Normal", "PET-209", "Dr. Kevin", "09:30 - 10:00", "Checked-In"))
        q_tree.insert("", "end", values=("3", "Normal", "PET-301", "Dr. Sarah", "10:00 - 10:30", "Scheduled"))
        q_tree.pack(fill="both", expand=True)

    # ---------------------------------------------------------
    # MODULE 3: Billing and Payment Management
    # ---------------------------------------------------------
    def build_billing_tab(self):
        container = ttk.Frame(self.tab_billing, padding=15)
        container.pack(fill="both", expand=True)

        bill_frame = ttk.LabelFrame(container, text="Invoice & Payment Calculation", padding=10)
        bill_frame.pack(fill="x", pady=5)

        ttk.Label(bill_frame, text="Pet ID:").grid(row=0, column=0, sticky="w", padx=5, pady=4)
        ttk.Entry(bill_frame, width=18).grid(row=0, column=1, padx=5, pady=4)

        ttk.Label(bill_frame, text="Service Charge (RM):").grid(row=0, column=2, sticky="w", padx=5, pady=4)
        ttk.Entry(bill_frame, width=18).grid(row=0, column=3, padx=5, pady=4)

        ttk.Label(bill_frame, text="Medicine Charge (RM):").grid(row=1, column=0, sticky="w", padx=5, pady=4)
        ttk.Entry(bill_frame, width=18).grid(row=1, column=1, padx=5, pady=4)

        ttk.Label(bill_frame, text="Emergency Surcharge (RM):").grid(row=1, column=2, sticky="w", padx=5, pady=4)
        ttk.Entry(bill_frame, width=18).grid(row=1, column=3, padx=5, pady=4)

        ttk.Label(bill_frame, text="Payment Received (RM):").grid(row=2, column=0, sticky="w", padx=5, pady=4)
        ttk.Entry(bill_frame, width=18).grid(row=2, column=1, padx=5, pady=4)

        ttk.Label(bill_frame, text="Bill Status:").grid(row=2, column=2, sticky="w", padx=5, pady=4)
        ttk.Label(bill_frame, text="PAID (Balance: RM 0.00)", font=("Segoe UI", 9, "bold")).grid(
            row=2, column=3, sticky="w", padx=5, pady=4
        )

        btn_frame = ttk.Frame(bill_frame)
        btn_frame.grid(row=3, column=0, columnspan=4, pady=8)
        ttk.Button(btn_frame, text="Calculate Bill (Apply 10% Member Discount)").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Process Payment & Generate Receipt").pack(side="left", padx=5)

        # Receipt Preview Box
        receipt_frame = ttk.LabelFrame(container, text="Generated Payment Receipt Preview", padding=10)
        receipt_frame.pack(fill="both", expand=True, pady=8)

        receipt_text = tk.Text(receipt_frame, height=8, font=("Consolas", 10))
        receipt_text.insert(
            "1.0",
            "=========================================================\n"
            "          PAWVET VETERINARY CENTRE - OFFICIAL RECEIPT    \n"
            "=========================================================\n"
            "Receipt No   : RCP-20261214-001   | Date : 2026-12-14\n"
            "Pet ID       : PET-209 (Max)      | Tier : Member (10%)\n"
            "Services     : Vaccination (RM 60.00 - RM 6.00 = RM 54.00)\n"
            "Medicines    : Rabies Vaccine x1 (RM 25.00 - No Discount)\n"
            "---------------------------------------------------------\n"
            "Total Bill   : RM 79.00   | Paid: RM 79.00 | Bal: RM 0.00\n"
            "=========================================================",
        )
        receipt_text.config(state="disabled")
        receipt_text.pack(fill="both", expand=True)


if __name__ == "__main__":
    root = tk.Tk()
    app = VCMSPrototypeApp(root)
    root.mainloop()