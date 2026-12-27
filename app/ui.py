
import customtkinter as ctk
import random

from app.task_manager import TaskManagerView

class TaskMachineApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Window configuration
        self.title("Task Machine")
        self.geometry("1100x720")
        self.minsize(900, 600)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Theme
        self.colors = {
            "background": "#151923",
            "sidebar": "#1C2230",
            "card": "#222B3A",
            "card_hover": "#2C3749",
            "accent": "#9675E8",
            "accent_hover": "#8060D0",
            "text": "#F0F1F5",
            "muted": "#9BA6B8",
            "success": "#55C99A",
            "warning": "#E8B75D",
            "danger": "#E87979",
        }

        self.configure(fg_color=self.colors["background"])

        # Temporary sample tasks
        self.demo_tasks = [
            "Write one paragraph",
            "Read one scientific paper",
            "Organize research notes",
            "Describe experimental results",
        ]

        self.current_page = "Dashboard"

        # Main layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_content()

        self.show_page("Dashboard")

    # -------------------------
    # SIDEBAR
    # -------------------------

    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0,
            fg_color=self.colors["sidebar"]
        )

        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        logo = ctk.CTkLabel(
            self.sidebar,
            text="🎡 TASK MACHINE",
            font=("Segoe UI", 19, "bold"),
            text_color=self.colors["text"]
        )
        logo.pack(padx=20, pady=(30, 5), anchor="w")

        subtitle = ctk.CTkLabel(
            self.sidebar,
            text="YOUR PERSONAL CHAOS MANAGER",
            font=("Segoe UI", 9),
            text_color=self.colors["muted"]
        )
        subtitle.pack(padx=20, pady=(0, 35), anchor="w")

        self.nav_buttons = {}

        navigation = [
            ("Dashboard", "⌂"),
            ("Tasks", "☷"),
            ("Projects", "▦"),
            ("Rewards", "☆"),
        ]

        for name, icon in navigation:

            button = ctk.CTkButton(
                self.sidebar,
                text=f"{icon}   {name}",
                anchor="w",
                height=42,
                corner_radius=8,
                fg_color="transparent",
                hover_color=self.colors["card_hover"],
                text_color=self.colors["text"],
                font=("Segoe UI", 14),
                command=lambda page=name: self.show_page(page)
            )

            button.pack(fill="x", padx=12, pady=4)
            self.nav_buttons[name] = button

        spacer = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )
        spacer.pack(fill="both", expand=True)

        version = ctk.CTkLabel(
            self.sidebar,
            text="TASK MACHINE v0.1.0",
            text_color=self.colors["muted"],
            font=("Segoe UI", 10)
        )
        version.pack(pady=20)

    # -------------------------
    # CONTENT
    # -------------------------

    def create_content(self):

        self.content = ctk.CTkFrame(
            self,
            fg_color="transparent",
            corner_radius=0
        )

        self.content.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=30,
            pady=25
        )

        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(1, weight=1)

        self.header = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )
        self.header.grid(row=0, column=0, sticky="ew", pady=(0, 20))

        self.page_title = ctk.CTkLabel(
            self.header,
            text="Dashboard",
            font=("Segoe UI", 28, "bold"),
            text_color=self.colors["text"]
        )
        self.page_title.pack(anchor="w")

        self.page_subtitle = ctk.CTkLabel(
            self.header,
            text="Ready for your next quest?",
            font=("Segoe UI", 13),
            text_color=self.colors["muted"]
        )
        self.page_subtitle.pack(anchor="w", pady=(3, 0))

        self.page_container = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        self.page_container.grid(
            row=1,
            column=0,
            sticky="nsew"
        )

        self.page_container.grid_columnconfigure(0, weight=1)

    # -------------------------
    # NAVIGATION
    # -------------------------

    def show_page(self, page):

        self.current_page = page

        for name, button in self.nav_buttons.items():

            if name == page:
                button.configure(
                    fg_color=self.colors["accent"],
                    hover_color=self.colors["accent_hover"]
                )
            else:
                button.configure(
                    fg_color="transparent",
                    hover_color=self.colors["card_hover"]
                )

        self.page_title.configure(text=page)

        subtitles = {
            "Dashboard": "Ready for your next quest?",
            "Tasks": "Manage your daily chaos.",
            "Projects": "Break big goals into tiny milestones.",
            "Rewards": "You deserve nice things.",
        }

        self.page_subtitle.configure(
            text=subtitles.get(page, "")
        )

        for widget in self.page_container.winfo_children():
            widget.destroy()

        if page == "Dashboard":
            self.build_dashboard()

        elif page == "Tasks":
            self.build_tasks()

        elif page == "Projects":
            self.build_placeholder("Your projects and milestones will live here.")

        elif page == "Rewards":
            self.build_placeholder("Your rewards will live here.")

    # -------------------------
    # DASHBOARD
    # -------------------------

    def build_dashboard(self):

        # Statistics
        stats_frame = ctk.CTkFrame(
            self.page_container,
            fg_color="transparent"
        )
        stats_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))

        for column in range(3):
            stats_frame.grid_columnconfigure(column, weight=1)

        stats = [
            ("ACTIVE TASKS", "0", self.colors["accent"]),
            ("PROJECTS", "0", self.colors["success"]),
            ("COMPLETED TODAY", "0", self.colors["warning"]),
        ]

        for index, (title, value, color) in enumerate(stats):

            card = ctk.CTkFrame(
                stats_frame,
                fg_color=self.colors["card"],
                corner_radius=12
            )

            card.grid(
                row=0,
                column=index,
                sticky="ew",
                padx=(0 if index == 0 else 8, 8 if index < 2 else 0)
            )

            ctk.CTkLabel(
                card,
                text=title,
                text_color=self.colors["muted"],
                font=("Segoe UI", 10, "bold")
            ).pack(anchor="w", padx=15, pady=(15, 5))

            ctk.CTkLabel(
                card,
                text=value,
                text_color=color,
                font=("Segoe UI", 27, "bold")
            ).pack(anchor="w", padx=15, pady=(0, 15))

        # Wheel card
        wheel_card = ctk.CTkFrame(
            self.page_container,
            fg_color=self.colors["card"],
            corner_radius=16
        )

        wheel_card.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(0, 20)
        )

        ctk.CTkLabel(
            wheel_card,
            text="🎡",
            font=("Segoe UI Emoji", 65)
        ).pack(pady=(25, 5))

        ctk.CTkLabel(
            wheel_card,
            text="LET FATE DECIDE",
            font=("Segoe UI", 22, "bold"),
            text_color=self.colors["text"]
        ).pack(pady=5)

        ctk.CTkLabel(
            wheel_card,
            text="Your next quest is just one spin away.",
            font=("Segoe UI", 13),
            text_color=self.colors["muted"]
        ).pack(pady=(0, 20))

        self.spin_button = ctk.CTkButton(
            wheel_card,
            text="SPIN THE WHEEL",
            height=48,
            width=240,
            corner_radius=10,
            fg_color=self.colors["accent"],
            hover_color=self.colors["accent_hover"],
            font=("Segoe UI", 14, "bold"),
            command=self.spin_wheel
        )

        self.spin_button.pack(pady=(0, 20))

        self.result_label = ctk.CTkLabel(
            wheel_card,
            text="",
            font=("Segoe UI", 15, "bold"),
            text_color=self.colors["success"]
        )

        self.result_label.pack(pady=(0, 15))

        # Quick actions
        actions = ctk.CTkFrame(
            self.page_container,
            fg_color="transparent"
        )
        actions.grid(row=2, column=0, sticky="ew")

        actions.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkButton(
            actions,
            text="+ ADD TASK",
            height=42,
            fg_color=self.colors["card"],
            hover_color=self.colors["card_hover"],
            command=lambda: self.show_page("Tasks")
        ).grid(row=0, column=0, sticky="ew", padx=(0, 6))

        ctk.CTkButton(
            actions,
            text="+ NEW PROJECT",
            height=42,
            fg_color=self.colors["card"],
            hover_color=self.colors["card_hover"],
            command=lambda: self.show_page("Projects")
        ).grid(row=0, column=1, sticky="ew", padx=(6, 0))

    # -------------------------
    # WHEEL
    # -------------------------

    def spin_wheel(self):

        if not self.demo_tasks:
            self.result_label.configure(
                text="No tasks available!"
            )
            return

        result = random.choice(self.demo_tasks)

        self.result_label.configure(
            text=f"YOUR NEXT QUEST: {result}"
        )


    def build_tasks(self):

        self.task_manager = TaskManagerView(
            self.page_container,
            self.colors
        )

        self.task_manager.grid(
            row=0,
            column=0,
            sticky="nsew"
        )   


    # -------------------------
    # PLACEHOLDER PAGES
    # -------------------------

    def build_placeholder(self, message):

        card = ctk.CTkFrame(
            self.page_container,
            fg_color=self.colors["card"],
            corner_radius=12
        )

        card.grid(row=0, column=0, sticky="ew", pady=20)

        ctk.CTkLabel(
            card,
            text=message,
            font=("Segoe UI", 16),
            text_color=self.colors["muted"]
        ).pack(padx=20, pady=40)


def run_app():
    app = TaskMachineApp()
    app.mainloop()
