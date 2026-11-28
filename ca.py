
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
import csv
from datetime import datetime


# =========================================================
# INTELLIGENT DEADLOCK DETECTION, ANALYSIS AND RECOVERY
# =========================================================

APP_TITLE = "DEADLOCK GUARD"
BG = "#0B1120"
PANEL = "#151F32"
PANEL2 = "#1C2940"
TEXT = "#E8EEF9"
MUTED = "#94A3B8"
BLUE = "#3B82F6"
GREEN = "#22C55E"
RED = "#EF4444"
ORANGE = "#F59E0B"
CYAN = "#06B6D4"


class DeadlockGuardApp:

    def __init__(self, root):
        self.root = root
        self.root.title(
            "Intelligent Deadlock Detection, Analysis and Recovery System"
        )
        self.root.geometry("1200x760")
        self.root.minsize(1000, 650)
        self.root.configure(bg=BG)

        self.resources = []
        self.available = []
        self.processes = []
        self.history = []
        self.last_deadlocked = []

        self.setup_style()
        self.create_layout()
        self.load_example()
        self.show_dashboard()

    # -----------------------------------------------------
    # STYLE
    # -----------------------------------------------------

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=PANEL,
            foreground=TEXT,
            fieldbackground=PANEL,
            rowheight=30,
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background=PANEL2,
            foreground=TEXT,
            font=("Segoe UI", 10, "bold"),
            padding=8
        )

        style.map(
            "Treeview",
            background=[("selected", BLUE)],
            foreground=[("selected", "white")]
        )

    # -----------------------------------------------------
    # MAIN LAYOUT
    # -----------------------------------------------------

    def create_layout(self):
        self.sidebar = tk.Frame(self.root, bg="#10192B", width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="🛡 DEADLOCK\nGUARD",
            bg="#10192B",
            fg=CYAN,
            font=("Segoe UI", 20, "bold"),
            justify="left"
        ).pack(anchor="w", padx=20, pady=25)

        tk.Label(
            self.sidebar,
            text="OPERATING SYSTEM PROJECT",
            bg="#10192B",
            fg=MUTED,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=20, pady=(0, 20))

        menu_items = [
            ("Dashboard", self.show_dashboard),
            ("Processes", self.show_processes),
            ("Resources", self.show_resources),
            ("Detection & Graph", self.show_detection),
            ("Recovery Center", self.show_recovery),
            ("History & Reports", self.show_history),
        ]

        for title, command in menu_items:
            self.make_button(
                self.sidebar,
                title,
                command,
                PANEL2
            ).pack(fill="x", padx=14, pady=5)

        self.make_button(
            self.sidebar,
            "LOAD DEADLOCK EXAMPLE",
            self.load_example,
            BLUE
        ).pack(fill="x", padx=14, pady=(25, 5))

        self.main_area = tk.Frame(self.root, bg=BG)
        self.main_area.pack(side="right", fill="both", expand=True)

        self.header = tk.Frame(self.main_area, bg=BG)
        self.header.pack(fill="x", padx=25, pady=20)

        self.page_title = tk.Label(
            self.header,
            text="Dashboard",
            bg=BG,
            fg=TEXT,
            font=("Segoe UI", 22, "bold")
        )
        self.page_title.pack(side="left")

        self.status_label = tk.Label(
            self.header,
            text="SYSTEM READY",
            bg=BG,
            fg=GREEN,
            font=("Segoe UI", 10, "bold")
        )
        self.status_label.pack(side="right")

        self.content = tk.Frame(self.main_area, bg=BG)
        self.content.pack(fill="both", expand=True, padx=25, pady=(0, 20))

    # -----------------------------------------------------
    # UI HELPERS
    # -----------------------------------------------------

    def make_button(self, parent, text, command, color=BLUE):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=10
        )

    def make_card(self, parent, title, value, color=BLUE):
        card = tk.Frame(parent, bg=PANEL, padx=18, pady=15)

        tk.Label(
            card,
            text=title,
            bg=PANEL,
            fg=MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w")

        tk.Label(
            card,
            text=value,
            bg=PANEL,
            fg=color,
            font=("Segoe UI", 24, "bold")
        ).pack(anchor="w", pady=(8, 0))

        return card

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def set_page(self, title):
        self.clear_content()
        self.page_title.config(text=title)

    def make_tree(self, parent, columns):
        tree = ttk.Treeview(
            parent,
            columns=columns,
            show="headings"
        )

        for column in columns:
            tree.heading(column, text=column)
            tree.column(column, width=120, anchor="center")

        tree.pack(fill="both", expand=True, pady=10)
        return tree

    # -----------------------------------------------------
    # DASHBOARD
    # -----------------------------------------------------

    def show_dashboard(self):
        self.set_page("System Dashboard")

        total_processes = len(self.processes)
        total_resources = len(self.resources)
        deadlocked = len(self.last_deadlocked)

        cards = tk.Frame(self.content, bg=BG)
        cards.pack(fill="x", pady=10)

        self.make_card(
            cards, "TOTAL PROCESSES",
            str(total_processes), BLUE
        ).pack(side="left", fill="x", expand=True, padx=5)

        self.make_card(
            cards, "RESOURCE TYPES",
            str(total_resources), CYAN
        ).pack(side="left", fill="x", expand=True, padx=5)

        self.make_card(
            cards, "DEADLOCKED PROCESSES",
            str(deadlocked), RED if deadlocked else GREEN
        ).pack(side="left", fill="x", expand=True, padx=5)

        info = tk.Frame(self.content, bg=PANEL, padx=20, pady=20)
        info.pack(fill="both", expand=True, pady=15)

        tk.Label(
            info,
            text="SYSTEM OVERVIEW",
            bg=PANEL,
            fg=TEXT,
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w")

        overview = (
            "\nThis application demonstrates Operating System "
            "deadlock detection and recovery.\n\n"
            "Features:\n"
            "• Process and resource management\n"
            "• Deadlock detection using Work-Finish algorithm\n"
            "• Resource Allocation Graph visualization\n"
            "• Simulated process recovery\n"
            "• Detection history and CSV reports\n\n"
            "Start by loading the example and running detection."
        )

        tk.Label(
            info,
            text=overview,
            bg=PANEL,
            fg=MUTED,
            justify="left",
            font=("Segoe UI", 11)
        ).pack(anchor="w", pady=10)

        self.make_button(
            info,
            "▶ RUN DEADLOCK DETECTION",
            self.run_detection,
            BLUE
        ).pack(anchor="w", pady=10)

    # -----------------------------------------------------
    # PROCESS MANAGEMENT
    # -----------------------------------------------------

    def show_processes(self):
        self.set_page("Process Management")

        top = tk.Frame(self.content, bg=BG)
        top.pack(fill="x")

        self.make_button(
            top, "+ ADD PROCESS",
            self.add_process, GREEN
        ).pack(side="left", padx=5)

        self.make_button(
            top, "REMOVE SELECTED",
            self.remove_process, RED
        ).pack(side="left", padx=5)

        columns = ["Process", "Allocation", "Request"]
        self.process_tree = self.make_tree(
            self.content, columns
        )

        self.refresh_process_tree()

    def refresh_process_tree(self):
        if not hasattr(self, "process_tree"):
            return

        for item in self.process_tree.get_children():
            self.process_tree.delete(item)

        for process in self.processes:
            self.process_tree.insert(
                "",
                "end",
                values=(
                    process["name"],
                    process["allocation"],
                    process["request"]
                )
            )

    def add_process(self):
        name = simpledialog.askstring(
            "Add Process",
            "Enter process name (example: P4):",
            parent=self.root
        )

        if not name:
            return

        name = name.strip()

        if any(p["name"] == name for p in self.processes):
            messagebox.showerror(
                "Error", "Process name already exists."
            )
            return

        if not self.resources:
            messagebox.showwarning(
                "Warning", "Add resources first."
            )
            return

        allocation = []
        request = []

        for resource in self.resources:
            allocated = simpledialog.askinteger(
                "Allocation",
                f"{name} allocated units of {resource}:",
                minvalue=0,
                parent=self.root
            )

            if allocated is None:
                return

            needed = simpledialog.askinteger(
                "Request",
                f"{name} requested units of {resource}:",
                minvalue=0,
                parent=self.root
            )

            if needed is None:
                return

            allocation.append(allocated)
            request.append(needed)

        self.processes.append({
            "name": name,
            "allocation": allocation,
            "request": request
        })

        self.last_deadlocked = []
        self.show_processes()

    def remove_process(self):
        selected = self.process_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Select Process",
                "Please select a process."
            )
            return

        values = self.process_tree.item(
            selected[0], "values"
        )
        name = values[0]

        for process in self.processes:
            if process["name"] == name:
                for i, amount in enumerate(
                    process["allocation"]
                ):
                    self.available[i] += amount

                self.processes.remove(process)
                break

        self.last_deadlocked = []
        self.show_processes()

    # -----------------------------------------------------
    # RESOURCE MANAGEMENT
    # -----------------------------------------------------

    def show_resources(self):
        self.set_page("Resource Management")

        top = tk.Frame(self.content, bg=BG)
        top.pack(fill="x")

        self.make_button(
            top, "+ ADD RESOURCE",
            self.add_resource, GREEN
        ).pack(side="left", padx=5)

        self.make_button(
            top, "REMOVE SELECTED",
            self.remove_resource, RED
        ).pack(side="left", padx=5)

        self.resource_tree = self.make_tree(
            self.content,
            ["Resource", "Available Units"]
        )

        self.refresh_resource_tree()

    def refresh_resource_tree(self):
        if not hasattr(self, "resource_tree"):
            return

        for item in self.resource_tree.get_children():
            self.resource_tree.delete(item)

        for name, amount in zip(
            self.resources, self.available
        ):
            self.resource_tree.insert(
                "", "end", values=(name, amount)
            )

    def add_resource(self):
        name = simpledialog.askstring(
            "Add Resource",
            "Resource name:",
            parent=self.root
        )

        if not name:
            return

        name = name.strip()

        if name in self.resources:
            messagebox.showerror(
                "Error", "Resource already exists."
            )
            return

        amount = simpledialog.askinteger(
            "Available Units",
            "Enter available units:",
            minvalue=0,
            parent=self.root
        )

        if amount is None:
            return

        self.resources.append(name)
        self.available.append(amount)

        for process in self.processes:
            process["allocation"].append(0)
            process["request"].append(0)

        self.last_deadlocked = []
        self.show_resources()

    def remove_resource(self):
        selected = self.resource_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Select Resource",
                "Please select a resource."
            )
            return

        values = self.resource_tree.item(
            selected[0], "values"
        )
        name = values[0]
        index = self.resources.index(name)

        allocated = sum(
            process["allocation"][index]
            for process in self.processes
        )

        if allocated > 0:
            messagebox.showerror(
                "Cannot Remove",
                "This resource is currently allocated."
            )
            return

        self.resources.pop(index)
        self.available.pop(index)

        for process in self.processes:
            process["allocation"].pop(index)
            process["request"].pop(index)

        self.last_deadlocked = []
        self.show_resources()

    # -----------------------------------------------------
    # DEADLOCK DETECTION
    # -----------------------------------------------------

    def detect_deadlock(self):
        work = self.available.copy()
        count = len(self.processes)

        finish = []

        for process in self.processes:
            if all(x == 0 for x in process["allocation"]):
                finish.append(True)
            else:
                finish.append(False)

        changed = True

        while changed:
            changed = False

            for i, process in enumerate(self.processes):
                if finish[i]:
                    continue

                can_finish = all(
                    process["request"][j] <= work[j]
                    for j in range(len(self.resources))
                )

                if can_finish:
                    for j in range(len(self.resources)):
                        work[j] += process["allocation"][j]

                    finish[i] = True
                    changed = True

        deadlocked = [
            self.processes[i]["name"]
            for i in range(count)
            if not finish[i]
        ]

        return deadlocked

    def run_detection(self):
        if not self.processes:
            messagebox.showwarning(
                "No Processes",
                "Add processes or load the example first."
            )
            return

        deadlocked = self.detect_deadlock()
        self.last_deadlocked = deadlocked

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        result = (
            "DEADLOCK DETECTED"
            if deadlocked
            else "NO DEADLOCK"
        )

        self.history.append({
            "time": timestamp,
            "result": result,
            "processes": ", ".join(deadlocked)
        })

        if deadlocked:
            self.status_label.config(
                text="DEADLOCK DETECTED",
                fg=RED
            )

            messagebox.showwarning(
                "Deadlock Detected",
                "Deadlocked Processes:\n\n"
                + ", ".join(deadlocked)
            )
        else:
            self.status_label.config(
                text="SYSTEM SAFE",
                fg=GREEN
            )

            messagebox.showinfo(
                "Detection Result",
                "No deadlock detected.\n"
                "System is in a safe state."
            )

        if self.page_title["text"] == "Detection & Graph":
            self.show_detection()

        elif self.page_title["text"] == "System Dashboard":
            self.show_dashboard()

    # -----------------------------------------------------
    # DETECTION PAGE AND GRAPH
    # -----------------------------------------------------

    def show_detection(self):
        self.set_page("Detection & Graph")

        self.make_button(
            self.content,
            "▶ RUN DEADLOCK DETECTION",
            self.run_detection,
            BLUE
        ).pack(anchor="w", pady=5)

        result_text = (
            "Deadlocked Processes: "
            + (
                ", ".join(self.last_deadlocked)
                if self.last_deadlocked
                else "None / Not detected"
            )
        )

        tk.Label(
            self.content,
            text=result_text,
            bg=BG,
            fg=RED if self.last_deadlocked else GREEN,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", pady=10)

        graph_frame = tk.Frame(
            self.content,
            bg=PANEL
        )
        graph_frame.pack(fill="both", expand=True)

        canvas = tk.Canvas(
            graph_frame,
            bg=PANEL,
            highlightthickness=0
        )
        canvas.pack(fill="both", expand=True)

        self.draw_graph(canvas)

    def draw_graph(self, canvas):
        canvas.delete("all")

        width = max(canvas.winfo_width(), 650)
        height = max(canvas.winfo_height(), 400)

        if not self.processes:
            canvas.create_text(
                width // 2,
                height // 2,
                text="No processes available",
                fill=MUTED,
                font=("Segoe UI", 14)
            )
            return

        process_count = len(self.processes)
        resource_count = len(self.resources)

        process_positions = {}
        resource_positions = {}

        for i, process in enumerate(self.processes):
            x = 130
            y = 70 + i * (
                max(50, (height - 120) // max(process_count, 1))
            )
            process_positions[process["name"]] = (x, y)

        for i, resource in enumerate(self.resources):
            x = width - 150
            y = 70 + i * (
                max(50, (height - 120) // max(resource_count, 1))
            )
            resource_positions[resource] = (x, y)

        # Resource -> Process edges (allocation)
        for process in self.processes:
            px, py = process_positions[process["name"]]

            for j, amount in enumerate(
                process["allocation"]
            ):
                if amount > 0:
                    resource = self.resources[j]
                    rx, ry = resource_positions[resource]

                    canvas.create_line(
                        rx - 35, ry,
                        px + 35, py,
                        fill=GREEN,
                        width=2,
                        arrow=tk.LAST
                    )

        # Process -> Resource edges (request)
        for process in self.processes:
            px, py = process_positions[process["name"]]

            for j, amount in enumerate(
                process["request"]
            ):
                if amount > 0:
                    resource = self.resources[j]
                    rx, ry = resource_positions[resource]

                    canvas.create_line(
                        px + 35, py,
                        rx - 35, ry,
                        fill=ORANGE,
                        width=2,
                        arrow=tk.LAST
                    )

        # Process nodes
        for process in self.processes:
            x, y = process_positions[process["name"]]

            color = (
                RED
                if process["name"] in self.last_deadlocked
                else BLUE
            )

            canvas.create_oval(
                x - 35, y - 25,
                x + 35, y + 25,
                fill=color,
                outline=color
            )

            canvas.create_text(
                x, y,
                text=process["name"],
                fill="white",
                font=("Segoe UI", 10, "bold")
            )

        # Resource nodes
        for resource in self.resources:
            x, y = resource_positions[resource]

            canvas.create_rectangle(
                x - 40, y - 25,
                x + 40, y + 25,
                fill=CYAN,
                outline=CYAN
            )

            canvas.create_text(
                x, y,
                text=resource,
                fill="#07111F",
                font=("Segoe UI", 9, "bold")
            )

        canvas.create_text(
            150, height - 35,
            text="Blue/Red = Process",
            fill=MUTED
        )

        canvas.create_text(
            380, height - 35,
            text="Green = Allocation",
            fill=GREEN
        )

        canvas.create_text(
            600, height - 35,
            text="Orange = Request",
            fill=ORANGE
        )

    # -----------------------------------------------------
    # RECOVERY
    # -----------------------------------------------------

    def show_recovery(self):
        self.set_page("Recovery Center")

        tk.Label(
            self.content,
            text="SIMULATED DEADLOCK RECOVERY",
            bg=BG,
            fg=TEXT,
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w", pady=10)

        tk.Label(
            self.content,
            text=(
                "Recovery releases the selected process's "
                "allocated resources in this project model.\n"
                "It does NOT terminate real operating-system processes."
            ),
            bg=BG,
            fg=MUTED,
            justify="left"
        ).pack(anchor="w", pady=5)

        self.recovery_tree = self.make_tree(
            self.content,
            ["Process", "Allocation", "Request"]
        )

        for process in self.processes:
            self.recovery_tree.insert(
                "",
                "end",
                values=(
                    process["name"],
                    process["allocation"],
                    process["request"]
                )
            )

        self.make_button(
            self.content,
            "⚡ RECOVER SELECTED PROCESS",
            self.recover_process,
            ORANGE
        ).pack(anchor="w", pady=10)

    def recover_process(self):
        selected = self.recovery_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Select Process",
                "Select a process to recover."
            )
            return

        values = self.recovery_tree.item(
            selected[0], "values"
        )
        name = values[0]

        confirm = messagebox.askyesno(
            "Confirm Recovery",
            f"Simulate recovery of {name}?\n\n"
            "Its allocated resources will be released."
        )

        if not confirm:
            return

        for process in self.processes:
            if process["name"] == name:
                for i, amount in enumerate(
                    process["allocation"]
                ):
                    self.available[i] += amount

                self.processes.remove(process)
                break

        self.last_deadlocked = []

        messagebox.showinfo(
            "Recovery Complete",
            f"{name} removed from the simulation.\n"
            "Allocated resources released."
        )

        self.show_recovery()

    # -----------------------------------------------------
    # HISTORY AND CSV REPORT
    # -----------------------------------------------------

    def show_history(self):
        self.set_page("History & Reports")

        self.make_button(
            self.content,
            "EXPORT CSV REPORT",
            self.export_csv,
            GREEN
        ).pack(anchor="w", pady=5)

        tree = self.make_tree(
            self.content,
            ["Timestamp", "Result", "Deadlocked Processes"]
        )

        for record in reversed(self.history):
            tree.insert(
                "",
                "end",
                values=(
                    record["time"],
                    record["result"],
                    record["processes"]
                )
            )

    def export_csv(self):
        if not self.history:
            messagebox.showwarning(
                "No History",
                "Run detection before exporting."
            )
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            title="Save Detection Report"
        )

        if not path:
            return

        try:
            with open(
                path,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:
                writer = csv.writer(file)

                writer.writerow([
                    "Timestamp",
                    "Result",
                    "Deadlocked Processes"
                ])

                for record in self.history:
                    writer.writerow([
                        record["time"],
                        record["result"],
                        record["processes"]
                    ])

            messagebox.showinfo(
                "Export Successful",
                "CSV report saved successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Export Error", str(error)
            )

    # -----------------------------------------------------
    # LOAD EXAMPLE
    # -----------------------------------------------------

    def load_example(self):
        self.resources = [
            "Printer",
            "Scanner",
            "Projector"
        ]

        self.available = [0, 0, 0]

        self.processes = [
            {
                "name": "P1",
                "allocation": [1, 0, 0],
                "request": [0, 1, 0]
            },
            {
                "name": "P2",
                "allocation": [0, 1, 0],
                "request": [0, 0, 1]
            },
            {
                "name": "P3",
                "allocation": [0, 0, 1],
                "request": [1, 0, 0]
            }
        ]

        self.last_deadlocked = []
        self.status_label.config(
            text="EXAMPLE LOADED",
            fg=CYAN
        )

        if hasattr(self, "process_tree"):
            self.refresh_process_tree()

        if hasattr(self, "resource_tree"):
            self.refresh_resource_tree()

        if self.page_title["text"] == "System Dashboard":
            self.show_dashboard()

        messagebox.showinfo(
            "Example Loaded",
            "Deadlock example loaded successfully.\n\n"
            "P1 holds Printer and requests Scanner.\n"
            "P2 holds Scanner and requests Projector.\n"
            "P3 holds Projector and requests Printer.\n\n"
            "Now click RUN DEADLOCK DETECTION."
        )


# =========================================================
# APPLICATION START
# =========================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = DeadlockGuardApp(root)
    root.mainloop()
