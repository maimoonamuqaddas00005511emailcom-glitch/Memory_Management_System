# =====================================================
# MEMORY MANAGEMENT SYSTEM
# OPERATING SYSTEM PROJECT
# Developed Using Python Tkinter
# =====================================================


# IMPORT LIBRARIES

import tkinter as tk

from tkinter import messagebox, ttk

# IMPORT OUR SECOND FILE

import style


# =====================================================
# MAIN WINDOW
# =====================================================

root = tk.Tk()

root.title(style.WINDOW_TITLE)

root.geometry(
    f"{style.WINDOW_WIDTH}x{style.WINDOW_HEIGHT}"
)

root.configure(bg=style.BACKGROUND)

root.resizable(False, False)


# =====================================================
# MEMORY VARIABLES
# =====================================================

TOTAL_MEMORY = 9000

processes = {}


# =====================================================
# MEMORY UPDATE FUNCTION
# =====================================================

def update_memory():

    # Calculate Used And Free Memory

    used_memory = sum(processes.values())

    free_memory = TOTAL_MEMORY - used_memory

    # Update Summary Cards

    total_label.config(
        text=f"{TOTAL_MEMORY:,} MB"
    )

    used_label.config(
        text=f"{used_memory:,} MB"
    )

    free_label.config(
        text=f"{free_memory:,} MB"
    )

    # Update Progress Bar

    progress["value"] = (
        used_memory / TOTAL_MEMORY
    ) * 100

    # Update Percentage

    percentage_label.config(
        text=f"{(used_memory / TOTAL_MEMORY) * 100:.1f}% Used"
    )

    # Clear Existing Table Data

    for item in process_table.get_children():

        process_table.delete(item)

    # Insert Updated Process Data

    for name, memory in processes.items():

        process_table.insert(
            "",
            "end",
            iid=name,
            values=(
                name,
                f"{memory:,} MB",
                "Allocated"
            )
        )

    # Update Memory Visualization

    memory_canvas.delete("all")

    x = 15

    y = 20

    width = 820

    height = 45

    used_width = (
        used_memory / TOTAL_MEMORY
    ) * width

    # Draw Used Memory

    if used_width > 0:

        memory_canvas.create_rectangle(
            x,
            y,
            x + used_width,
            y + height,
            fill=style.MEMORY_USED,
            outline=""
        )

    # Draw Free Memory

    if used_width < width:

        memory_canvas.create_rectangle(
            x + used_width,
            y,
            x + width,
            y + height,
            fill=style.MEMORY_FREE,
            outline=""
        )

    # Display Memory Information

    memory_canvas.create_text(
        x + width / 2,
        y + height / 2,
        text=f"{used_memory:,} MB Used  |  {free_memory:,} MB Free",
        fill=style.WHITE,
        font=("Arial", 11, "bold")
    )


# =====================================================
# SELECT PROCESS FROM TABLE
# =====================================================

def select_process(event):

    selected = process_table.selection()

    if not selected:

        return

    process_name = selected[0]

    if process_name in processes:

        # Clear Previous Input

        name_entry.delete(0, tk.END)

        memory_entry.delete(0, tk.END)

        # Insert Selected Process Name

        name_entry.insert(
            0,
            process_name
        )

        # Insert Selected Memory Size

        memory_entry.insert(
            0,
            str(processes[process_name])
        )


# =====================================================
# ALLOCATE OR UPDATE MEMORY
# =====================================================

def allocate_memory():

    # Get Input Values

    name = name_entry.get().strip()

    memory_text = memory_entry.get().strip()

    # Check Empty Fields

    if name == "" or memory_text == "":

        messagebox.showwarning(
            "Input Error",
            "Please enter process name and memory size."
        )

        return

    # Validate Memory Input

    try:

        memory = int(memory_text)

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Memory size must be a valid number."
        )

        return

    # Check Positive Memory

    if memory <= 0:

        messagebox.showerror(
            "Invalid Memory",
            "Memory size must be greater than zero."
        )

        return

    # Get Previous Process Memory

    old_memory = processes.get(name, 0)

    # Calculate Available Memory

    used_memory = sum(processes.values())

    available_memory = (
        TOTAL_MEMORY - used_memory + old_memory
    )

    # Check Available Memory

    if memory > available_memory:

        messagebox.showerror(
            "Insufficient Memory",
            f"Only {available_memory:,} MB is available."
        )

        return

    # Allocate Or Update Process

    processes[name] = memory

    # Clear Input Fields

    name_entry.delete(0, tk.END)

    memory_entry.delete(0, tk.END)

    # Update Application

    update_memory()

    # Show Success Message

    if old_memory > 0:

        messagebox.showinfo(
            "Process Updated",
            f"{name} memory updated from "
            f"{old_memory} MB to {memory} MB."
        )

    else:

        messagebox.showinfo(
            "Memory Allocated",
            f"{memory} MB successfully allocated to {name}."
        )


# =====================================================
# DEALLOCATE MEMORY
# =====================================================

def deallocate_memory():

    # Get Selected Process

    selected = process_table.selection()

    # Check Selection

    if not selected:

        messagebox.showwarning(
            "Selection Error",
            "Please select a process from the table first."
        )

        return

    # Get Process Name

    process_name = selected[0]

    # Check Process Exists

    if process_name not in processes:

        messagebox.showerror(
            "Error",
            "Selected process was not found."
        )

        return

    # Release Memory

    memory = processes.pop(process_name)

    # Clear Input Fields

    name_entry.delete(0, tk.END)

    memory_entry.delete(0, tk.END)

    # Update Application

    update_memory()

    # Show Success Message

    messagebox.showinfo(
        "Memory Released",
        f"{memory} MB successfully released from {process_name}."
    )


# =====================================================
# RESET ALL MEMORY
# =====================================================

def reset_memory():

    # Check Empty Memory

    if not processes:

        messagebox.showinfo(
            "Information",
            "Memory is already empty."
        )

        return

    # Ask For Confirmation

    answer = messagebox.askyesno(
        "Reset Memory",
        "Are you sure you want to remove all processes?"
    )

    if answer:

        # Remove All Processes

        processes.clear()

        # Clear Input Fields

        name_entry.delete(0, tk.END)

        memory_entry.delete(0, tk.END)

        # Update Application

        update_memory()

        # Show Success Message

        messagebox.showinfo(
            "Reset Successful",
            "All processes have been removed."
        )


# =====================================================
# HEADER SECTION
# =====================================================

header = tk.Frame(
    root,
    bg=style.HEADER,
    height=100
)

header.pack(fill="x")

header.pack_propagate(False)


# Project Title

tk.Label(
    header,
    text="MEMORY MANAGEMENT SYSTEM",
    font=style.HEADING_FONT,
    bg=style.HEADER,
    fg=style.WHITE
).pack(pady=(19, 3))


# Project Subtitle

tk.Label(
    header,
    text="OPERATING SYSTEM PROJECT  |  PYTHON TKINTER",
    font=("Arial", 9, "bold"),
    bg=style.HEADER,
    fg=style.MUTED
).pack()


# =====================================================
# MEMORY SUMMARY SECTION
# =====================================================

summary = tk.Frame(
    root,
    bg=style.BACKGROUND
)

summary.pack(
    fill="x",
    padx=25,
    pady=20
)


# =====================================================
# CREATE MEMORY CARDS
# =====================================================

def create_card(parent, title, color):

    card = tk.Frame(
        parent,
        bg=style.CARD,
        padx=15,
        pady=12,
        highlightbackground=style.CARD_BORDER,
        highlightthickness=1
    )

    card.pack(
        side="left",
        expand=True,
        fill="x",
        padx=7
    )

    # Card Title

    tk.Label(
        card,
        text=title,
        font=("Arial", 10, "bold"),
        bg=style.CARD,
        fg=style.LIGHT_TEXT
    ).pack()

    # Card Value

    value = tk.Label(
        card,
        text="0 MB",
        font=style.CARD_FONT,
        bg=style.CARD,
        fg=color
    )

    value.pack(pady=5)

    return value


# Create Three Cards

total_label = create_card(
    summary,
    "TOTAL MEMORY",
    style.WHITE
)

used_label = create_card(
    summary,
    "USED MEMORY",
    style.PRIMARY
)

free_label = create_card(
    summary,
    "FREE MEMORY",
    style.SUCCESS
)


# =====================================================
# ALLOCATION SECTION
# =====================================================

allocation_frame = tk.LabelFrame(
    root,
    text="  MEMORY ALLOCATION / UPDATE  ",
    font=style.SUBHEADING_FONT,
    bg=style.BACKGROUND,
    fg=style.PRIMARY,
    padx=15,
    pady=12
)

allocation_frame.pack(
    fill="x",
    padx=32,
    pady=5
)


# Process Name Label

tk.Label(
    allocation_frame,
    text="Process Name:",
    bg=style.BACKGROUND,
    fg=style.WHITE,
    font=style.MAIN_FONT
).grid(
    row=0,
    column=0,
    padx=10,
    pady=12
)


# Process Name Entry

name_entry = tk.Entry(
    allocation_frame,
    font=style.MAIN_FONT,
    width=23,
    bg=style.INPUT_BG,
    fg=style.WHITE,
    insertbackground=style.WHITE,
    relief="flat",
    highlightthickness=1,
    highlightbackground=style.INPUT_BORDER
)

name_entry.grid(
    row=0,
    column=1,
    padx=5,
    ipady=7
)


# Memory Size Label

tk.Label(
    allocation_frame,
    text="Memory Size (MB):",
    bg=style.BACKGROUND,
    fg=style.WHITE,
    font=style.MAIN_FONT
).grid(
    row=0,
    column=2,
    padx=10
)


# Memory Size Entry

memory_entry = tk.Entry(
    allocation_frame,
    font=style.MAIN_FONT,
    width=16,
    bg=style.INPUT_BG,
    fg=style.WHITE,
    insertbackground=style.WHITE,
    relief="flat",
    highlightthickness=1,
    highlightbackground=style.INPUT_BORDER
)

memory_entry.grid(
    row=0,
    column=3,
    padx=5,
    ipady=7
)


# =====================================================
# ALLOCATE BUTTON
# =====================================================

tk.Button(
    allocation_frame,
    text="Allocate / Update",
    bg=style.PRIMARY,
    fg=style.WHITE,
    activebackground="#0891B2",
    activeforeground=style.WHITE,
    font=("Arial", 10, "bold"),
    width=17,
    relief="flat",
    cursor="hand2",
    command=allocate_memory
).grid(
    row=1,
    column=1,
    pady=15
)


# =====================================================
# DEALLOCATE BUTTON
# =====================================================

tk.Button(
    allocation_frame,
    text="Deallocate",
    bg=style.WARNING,
    fg=style.WHITE,
    activebackground="#D97706",
    activeforeground=style.WHITE,
    font=("Arial", 10, "bold"),
    width=15,
    relief="flat",
    cursor="hand2",
    command=deallocate_memory
).grid(
    row=1,
    column=2,
    pady=15
)


# =====================================================
# PROCESS MANAGEMENT TABLE
# =====================================================

table_frame = tk.LabelFrame(
    root,
    text="  PROCESS MANAGEMENT  ",
    font=style.SUBHEADING_FONT,
    bg=style.BACKGROUND,
    fg=style.PRIMARY,
    padx=15,
    pady=10
)

table_frame.pack(
    fill="x",
    padx=32,
    pady=10
)


# Configure Table Style

table_style = ttk.Style()

style.configure_table_style(table_style)


# Table Columns

columns = (
    "Process Name",
    "Memory (MB)",
    "Status"
)


# Create Treeview

process_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=5
)


# Configure Columns

for col in columns:

    process_table.heading(
        col,
        text=col
    )

    process_table.column(
        col,
        anchor="center",
        width=260
    )


# Display Table

process_table.pack(
    fill="x",
    pady=5
)


# Connect Table Selection Event

process_table.bind(
    "<<TreeviewSelect>>",
    select_process
)


# =====================================================
# MEMORY VISUALIZATION
# =====================================================

visual_frame = tk.LabelFrame(
    root,
    text="  MEMORY UTILIZATION VISUALIZATION  ",
    font=style.SUBHEADING_FONT,
    bg=style.BACKGROUND,
    fg=style.PRIMARY,
    padx=15,
    pady=10
)

visual_frame.pack(
    fill="x",
    padx=32,
    pady=5
)


# Memory Canvas

memory_canvas = tk.Canvas(
    visual_frame,
    width=850,
    height=65,
    bg=style.CARD,
    highlightthickness=0
)

memory_canvas.pack(pady=5)


# Progress Bar Style

style.configure_progress_style(table_style)


# Progress Bar

progress = ttk.Progressbar(
    visual_frame,
    length=820,
    mode="determinate",
    maximum=100,
    style="Memory.Horizontal.TProgressbar"
)

progress.pack(pady=5)


# Percentage Label

percentage_label = tk.Label(
    visual_frame,
    text="0.0% Used",
    font=("Arial", 10, "bold"),
    bg=style.BACKGROUND,
    fg=style.PRIMARY
)

percentage_label.pack(pady=5)


# =====================================================
# RESET BUTTON
# =====================================================

tk.Button(
    root,
    text="RESET ALL MEMORY",
    bg=style.DANGER,
    fg=style.WHITE,
    activebackground="#DC2626",
    activeforeground=style.WHITE,
    font=("Arial", 10, "bold"),
    width=22,
    relief="flat",
    cursor="hand2",
    command=reset_memory
).pack(pady=12)


# =====================================================
# START APPLICATION
# =====================================================

update_memory()

root.mainloop()