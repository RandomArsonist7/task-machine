
import customtkinter as ctk
from datetime import datetime

from app.database import (
    add_task,
    get_tasks,
    complete_task,
    delete_task,
    update_task,
    get_completed_tasks,
    restore_task,
)


class TaskManagerView(ctk.CTkFrame):

    def __init__(self, parent, colors):
        super().__init__(parent, fg_color="transparent")

        self.colors = colors
        self.category_filter = "All"
        self.current_view = "active"

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)

        self.build_header()
        self.build_add_form()
        self.build_filters()
        self.build_task_list()

        self.refresh_tasks()

    # -------------------------
    # HEADER
    # -------------------------

    def build_header(self):

        header = ctk.CTkFrame(
            self,
            fg_color=self.colors["card"],
            corner_radius=12
        )
        header.grid(row=0, column=0, sticky="ew", pady=(0, 15))

        header.grid_columnconfigure((0, 1), weight=1)

        self.active_count = ctk.CTkLabel(
            header,
            text="0 ACTIVE TASKS",
            font=("Segoe UI", 16, "bold"),
            text_color=self.colors["accent"]
        )
        self.active_count.grid(
            row=0, column=0, padx=20, pady=18, sticky="w"
        )

        self.completed_count = ctk.CTkLabel(
            header,
            text="0 COMPLETED",
            font=("Segoe UI", 13),
            text_color=self.colors["success"]
        )
        self.completed_count.grid(
            row=0, column=1, padx=20, pady=18, sticky="e"
        )

        self.view_buttons = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )
        self.view_buttons.grid(
            row=1, column=0, columnspan=2,
            padx=15, pady=(0, 12), sticky="ew"
        )

        self.active_view_button = ctk.CTkButton(
            self.view_buttons,
            text="ACTIVE TASKS",
            command=lambda: self.switch_view("active"),
            fg_color=self.colors["accent"],
            hover_color=self.colors["accent_hover"]
        )
        self.active_view_button.pack(side="left", padx=5)

        self.history_view_button = ctk.CTkButton(
            self.view_buttons,
            text="COMPLETED HISTORY",
            command=lambda: self.switch_view("completed"),
            fg_color=self.colors["card_hover"],
            hover_color=self.colors["accent_hover"]
        )
        self.history_view_button.pack(side="left", padx=5)

    # -------------------------
    # ADD TASK FORM
    # -------------------------

    def build_add_form(self):

        form = ctk.CTkFrame(
            self,
            fg_color=self.colors["card"],
            corner_radius=12
        )
        form.grid(row=1, column=0, sticky="ew", pady=(0, 15))

        form.grid_columnconfigure(0, weight=1)
        form.grid_columnconfigure(1, weight=1)
        form.grid_columnconfigure(2, weight=1)

        self.title_input = ctk.CTkEntry(
            form,
            placeholder_text="What needs to be done?",
            height=42,
            font=("Segoe UI", 13)
        )
        self.title_input.grid(
            row=0, column=0, columnspan=3,
            padx=15, pady=(15, 10), sticky="ew"
        )
        self.title_input.bind(
            "<Return>",
            lambda event: self.add_new_task()
        )

        self.category_input = ctk.CTkComboBox(
            form,
            values=["General", "Thesis", "Research", "Personal"],
            height=38,
            font=("Segoe UI", 12),
            state="normal"
        )
        self.category_input.set("General")
        self.category_input.grid(
            row=1, column=0,
            padx=(15, 5), pady=(0, 15), sticky="ew"
        )

        self.priority_input = ctk.CTkComboBox(
            form,
            values=["Critical", "Urgent", "Normal", "Low"],
            height=38,
            font=("Segoe UI", 12),
            state="readonly"
        )
        self.priority_input.set("Normal")
        self.priority_input.grid(
            row=1, column=1,
            padx=5, pady=(0, 15), sticky="ew"
        )

        self.deadline_input = ctk.CTkEntry(
            form,
            placeholder_text="YYYY-MM-DD",
            height=38,
            width=125,
            font=("Segoe UI", 11)
        )
        self.deadline_input.grid(
            row=1, column=2,
            padx=5, pady=(0, 15), sticky="ew"
        )

        self.add_button = ctk.CTkButton(
            form,
            text="+ ADD",
            height=38,
            width=100,
            fg_color=self.colors["accent"],
            hover_color=self.colors["accent_hover"],
            font=("Segoe UI", 12, "bold"),
            command=self.add_new_task
        )
        self.add_button.grid(
            row=1, column=3,
            padx=(5, 15), pady=(0, 15)
        )

    # -------------------------
    # FILTERS
    # -------------------------

    def build_filters(self):

        filters = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        filters.grid(
            row=2, column=0,
            sticky="ew", pady=(0, 10)
        )

        ctk.CTkLabel(
            filters,
            text="FILTER BY CATEGORY",
            font=("Segoe UI", 10, "bold"),
            text_color=self.colors["muted"]
        ).pack(side="left", padx=(5, 10))

        self.filter_input = ctk.CTkComboBox(
            filters,
            values=["All"],
            width=180,
            height=32,
            state="readonly",
            command=self.change_filter
        )
        self.filter_input.set("All")
        self.filter_input.pack(side="left")

    # -------------------------
    # TASK LIST
    # -------------------------

    def build_task_list(self):

        self.task_list = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            corner_radius=0
        )
        self.task_list.grid(
            row=3, column=0,
            sticky="nsew"
        )

        self.task_list.grid_columnconfigure(0, weight=1)

    
    def refresh_tasks(self):

        for widget in self.task_list.winfo_children():
            widget.destroy()

        # Get tasks depending on selected view
        if self.current_view == "active":
            tasks = get_tasks()
        else:
            tasks = get_completed_tasks()

        all_tasks = get_tasks(include_completed=True)

        # Update counters
        completed_count = sum(
            1 for task in all_tasks if task["is_completed"]
        )

        self.active_count.configure(
            text=f"{len(get_tasks())} ACTIVE TASKS"
        )

        self.completed_count.configure(
            text=f"{completed_count} COMPLETED"
        )

        # Update category filters
        categories = sorted({
            task["category"] for task in all_tasks
        })

        filter_values = ["All"] + categories
        self.filter_input.configure(values=filter_values)

        if self.category_filter not in filter_values:
            self.category_filter = "All"
            self.filter_input.set("All")

        # Apply category filter
        if self.category_filter != "All":
            tasks = [
                task for task in tasks
                if task["category"] == self.category_filter
            ]

        # Empty state
        if not tasks:
            ctk.CTkLabel(
                self.task_list,
                text="No tasks here. Enjoy the peace. ☕",
                font=("Segoe UI", 15),
                text_color=self.colors["muted"]
            ).grid(row=0, column=0, pady=40)

            return

        for index, task in enumerate(tasks):
            self.create_task_card(task, index)


    def create_task_card(self, task, index):

        card = ctk.CTkFrame(
            self.task_list,
            fg_color=self.colors["card"],
            corner_radius=10
        )
        card.grid(
            row=index,
            column=0,
            sticky="ew",
            pady=5
        )

        card.grid_columnconfigure(1, weight=1)

        if self.current_view == "active":
            complete_button = ctk.CTkButton(
                card,
                text="✓",
                width=32,
                height=32,
                fg_color="transparent",
                hover_color=self.colors["success"],
                text_color=self.colors["success"],
                command=lambda task_id=task["id"]: self.finish_task(task_id)
            )
            complete_button.grid(
                row=0, column=0, padx=(10, 5), pady=12
            )

        details = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
        details.grid(
            row=0, column=1,
            sticky="ew", padx=5, pady=10
        )

        ctk.CTkLabel(
            details,
            text=task["title"],
            font=("Segoe UI", 14, "bold"),
            text_color=self.colors["text"],
            anchor="w"
        ).pack(anchor="w")

        metadata = (
            f'{task["category"]}  ·  {task["priority"]}'
        )

        if task["deadline"]:
            metadata += f'  ·  Due: {task["deadline"]}'

        ctk.CTkLabel(
            details,
            text=metadata,
            font=("Segoe UI", 11),
            text_color=self.colors["muted"],
            anchor="w"
        ).pack(anchor="w", pady=(3, 0))

        if self.current_view == "completed":
            completed_at = task.get("completed_at") or "Unknown date"

            ctk.CTkLabel(
                details,
                text=f"Completed: {completed_at}",
                font=("Segoe UI", 10),
                text_color=self.colors["success"]
            ).pack(anchor="w", pady=(3, 0))

        if self.current_view == "active":
            edit_button = ctk.CTkButton(
                card,
                text="✎",
                width=32,
                height=32,
                fg_color="transparent",
                hover_color=self.colors["accent"],
                text_color=self.colors["accent"],
                command=lambda t=task: self.edit_task(t)
            )
            edit_button.grid(
                row=0, column=2, padx=5, pady=12
            )

        if self.current_view == "completed":
            restore_button = ctk.CTkButton(
                card,
                text="↶",
                width=32,
                height=32,
                fg_color="transparent",
                hover_color=self.colors["success"],
                text_color=self.colors["success"],
                command=lambda task_id=task["id"]: self.restore_completed_task(task_id)
            )
            restore_button.grid(
                row=0, column=2, padx=5, pady=12
            )

        delete_button = ctk.CTkButton(
            card,
            text="×",
            width=32,
            height=32,
            fg_color="transparent",
            hover_color=self.colors["danger"],
            text_color=self.colors["danger"],
            command=lambda task_id=task["id"]: self.remove_task(task_id)
        )
        delete_button.grid(
            row=0, column=3,
            padx=(5, 10), pady=12
        )

    # -------------------------
    # ADD TASK
    # -------------------------

    def add_new_task(self):

        title = self.title_input.get().strip()
        category = self.category_input.get().strip() or "General"
        priority = self.priority_input.get()
        deadline = self.deadline_input.get().strip() or None

        if not title:
            return

        if deadline:
            try:
                datetime.strptime(deadline, "%Y-%m-%d")
            except ValueError:
                self.deadline_input.configure(
                    border_color=self.colors["danger"]
                )
                return

        self.deadline_input.configure(
            border_color=("gray", "gray")
        )

        add_task(title, category, priority, deadline)

        self.title_input.delete(0, "end")
        self.deadline_input.delete(0, "end")

        self.refresh_tasks()

    # -------------------------
    # COMPLETE TASK
    # -------------------------

    def finish_task(self, task_id):

        complete_task(task_id)
        self.refresh_tasks()

    # -------------------------
    # DELETE TASK
    # -------------------------

    def remove_task(self, task_id):

        delete_task(task_id)
        self.refresh_tasks()

    # -------------------------
    # EDIT TASK
    # -------------------------

    def edit_task(self, task):

        dialog = ctk.CTkToplevel(self)
        dialog.title("Edit task")
        dialog.geometry("420x390")
        dialog.resizable(False, False)
        dialog.configure(
            fg_color=self.colors["background"]
        )
        dialog.transient(self.winfo_toplevel())
        dialog.grab_set()

        ctk.CTkLabel(
            dialog,
            text="EDIT TASK",
            font=("Segoe UI", 22, "bold"),
            text_color=self.colors["text"]
        ).pack(padx=25, pady=(25, 20))

        title_entry = ctk.CTkEntry(
            dialog,
            height=40,
            placeholder_text="Task title"
        )
        title_entry.pack(
            fill="x", padx=25, pady=7
        )
        title_entry.insert(0, task["title"])

        category_entry = ctk.CTkComboBox(
            dialog,
            values=["General", "Thesis", "Research", "Personal"],
            height=38,
            state="normal"
        )
        category_entry.pack(
            fill="x", padx=25, pady=7
        )
        category_entry.set(task["category"])

        priority_entry = ctk.CTkComboBox(
            dialog,
            values=["Critical", "Urgent", "Normal", "Low"],
            height=38,
            state="readonly"
        )
        priority_entry.pack(
            fill="x", padx=25, pady=7
        )
        priority_entry.set(task["priority"])

        deadline_entry = ctk.CTkEntry(
            dialog,
            height=38,
            placeholder_text="YYYY-MM-DD"
        )
        deadline_entry.pack(
            fill="x", padx=25, pady=7
        )
        deadline_entry.insert(
            0, task["deadline"] or ""
        )

        error_label = ctk.CTkLabel(
            dialog,
            text="",
            text_color=self.colors["danger"],
            font=("Segoe UI", 11)
        )
        error_label.pack(pady=3)

        def save_changes():

            title = title_entry.get().strip()
            category = category_entry.get().strip() or "General"
            priority = priority_entry.get()
            deadline = deadline_entry.get().strip() or None

            if not title:
                error_label.configure(
                    text="Task title cannot be empty."
                )
                return

            if deadline:
                try:
                    datetime.strptime(deadline, "%Y-%m-%d")
                except ValueError:
                    error_label.configure(
                        text="Use the YYYY-MM-DD date format."
                    )
                    return

            update_task(
                task["id"],
                title,
                category,
                priority,
                deadline
            )

            dialog.destroy()
            self.refresh_tasks()

        ctk.CTkButton(
            dialog,
            text="SAVE CHANGES",
            height=42,
            fg_color=self.colors["accent"],
            hover_color=self.colors["accent_hover"],
            command=save_changes
        ).pack(
            fill="x", padx=25, pady=(10, 20)
        )

    # -------------------------
    # CATEGORY FILTER
    # -------------------------

    def change_filter(self, value):

        self.category_filter = value
        self.refresh_tasks()

    def switch_view(self, view):

        self.current_view = view

        if view == "active":
            self.active_view_button.configure(
                fg_color=self.colors["accent"]
            )
            self.history_view_button.configure(
                fg_color=self.colors["card_hover"]
            )
        else:
            self.active_view_button.configure(
                fg_color=self.colors["card_hover"]
            )
            self.history_view_button.configure(
                fg_color=self.colors["accent"]
            )

        self.refresh_tasks()

    def restore_completed_task(self, task_id):

        restore_task(task_id)
        self.refresh_tasks()