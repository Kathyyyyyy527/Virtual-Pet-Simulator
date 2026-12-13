import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("My Virtual Pet")
root.geometry("600x650")
root.configure(bg="#FFF5E6")

# Create the title
title = tk.Label(
    root,
    text="My Virtual Pet",
    font=("Arial", 26, "bold"),
    bg="#FFF5E6",
    fg="#8B5E3C"
)
title.pack(pady=20)
# Create a canvas
canvas = tk.Canvas(root, width=300, height=220,
                   bg="#FFF5E6", highlightthickness=0)
canvas.pack()

# Cat ears
canvas.create_polygon(65, 90, 70, 20, 130, 65,
                      fill="#FFB66B", outline="#8B5E3C", width=3)

canvas.create_polygon(170, 65, 230, 20, 235, 90,
                      fill="#FFB66B", outline="#8B5E3C", width=3)

# Inner ears
canvas.create_polygon(78, 70, 80, 40, 110, 65,
                      fill="#FF9999")

canvas.create_polygon(190, 65, 220, 40, 222, 70,
                      fill="#FF9999")

# Cat face
canvas.create_oval(55, 50, 245, 195,
                   fill="#FFB66B", outline="#8B5E3C", width=3)

# Nose
canvas.create_polygon(143, 130, 157, 130, 150, 138,
                      fill="#E88080")

# Blush
canvas.create_oval(75, 130, 100, 143,
                   fill="#FF9999", outline="")

canvas.create_oval(200, 130, 225, 143,
                   fill="#FF9999", outline="")

# Whiskers
for y in [140, 150, 160]:
    canvas.create_line(35, y, 75, y, width=2)
    canvas.create_line(225, y, 265, y, width=2)
# Pet status
stats = {
    "Fullness": 80,
    "Happiness": 90,
    "Energy": 70,
    "Cleanliness": 85
}

# Status bar colors
colors = {
    "Fullness": "#FFB66B",
    "Happiness": "#FF9EB5",
    "Energy": "#98D8A5",
    "Cleanliness": "#91C9F7"
}

bars = {}
labels = {}

# Create status bars
for name in stats:
    frame = tk.Frame(root, bg="#FFF5E6")
    frame.pack(pady=5)

    label = tk.Label(
        frame,
        text=name,
        font=("Arial", 14, "bold"),
        bg="#FFF5E6",
        fg="#8B5E3C",
        width=12,
        anchor="w"
    )
    label.pack(side="left")

    bar = tk.Canvas(
        frame,
        width=200,
        height=18,
        bg="#EDE0D4",
        highlightthickness=0
    )
    bar.pack(side="left", padx=10)

    bar.create_rectangle(
        0, 0, stats[name] * 2, 18,
        fill=colors[name],
        outline=""
    )

    number = tk.Label(
        frame,
        text=str(stats[name]) + "/100",
        font=("Arial", 12),
        bg="#FFF5E6",
        fg="#8B5E3C",
        width=8
    )
    number.pack(side="left")

    bars[name] = bar
    labels[name] = number
# Update all status bars
def update_status():
    update_face()
    for name in stats:
        stats[name] = max(0, min(100, stats[name]))

        bars[name].delete("all")

        bars[name].create_rectangle(
            0, 0, stats[name] * 2, 18,
            fill=colors[name],
            outline=""
        )

        labels[name].config(
            text=str(stats[name]) + "/100"
        )


# Feed the cat
def feed():
    stats["Fullness"] += 20
    message.config(text="Yummy! I love food!")
    update_status()


# Play with the cat
def play():
    if stats["Energy"] >= 10:
        stats["Happiness"] += 15
        stats["Energy"] -= 10
        stats["Fullness"] -= 5
        message.config(text="That was so much fun!")
    else:
        message.config(text="I'm too tired to play!")

    update_status()


# Let the cat sleep
def sleep():
    stats["Energy"] += 25
    stats["Fullness"] -= 5
    message.config(text="Zzz... I feel refreshed!")
    update_status()


# Give the cat a bath
def bath():
    stats["Cleanliness"] += 25
    stats["Happiness"] -= 5
    message.config(text="I'm clean and fluffy now!")
    update_status()


# Create a message
message = tk.Label(
    root,
    text="Hello! Take care of me!",
    font=("Arial", 15, "italic"),
    bg="#FFF5E6",
    fg="#B87550"
)
message.pack(pady=15)


# Create buttons
button_frame = tk.Frame(root, bg="#FFF5E6")
button_frame.pack()

tk.Button(button_frame, text="Feed",
          font=("Arial", 14), width=7,
          command=feed).pack(side="left", padx=5)

tk.Button(button_frame, text="Play",
          font=("Arial", 14), width=7,
          command=play).pack(side="left", padx=5)

tk.Button(button_frame, text="Sleep",
          font=("Arial", 14), width=7,
          command=sleep).pack(side="left", padx=5)

tk.Button(button_frame, text="Bath",
          font=("Arial", 14), width=7,
          command=bath).pack(side="left", padx=5)
# Automatically decrease pet status
def decrease_stats():
    stats["Fullness"] -= 3
    stats["Happiness"] -= 2
    stats["Energy"] -= 2
    stats["Cleanliness"] -= 1

    update_status()

    # Check the pet's needs
    if stats["Fullness"] < 30:
        message.config(text="I'm hungry! Please feed me!")

    elif stats["Energy"] < 30:
        message.config(text="I'm sleepy! I need a nap!")

    elif stats["Happiness"] < 30:
        message.config(text="I'm bored! Play with me!")

    elif stats["Cleanliness"] < 30:
        message.config(text="I need a bath!")

    else:
        message.config(text="I'm feeling great!")

    root.after(5000, decrease_stats)


# Start the timer
root.after(5000, decrease_stats)
# Change the cat's facial expression
def update_face():
    canvas.delete("face")

    # Sleepy
    if stats["Energy"] < 30:
        canvas.create_line(100, 115, 115, 115,
                           width=3, tags="face")
        canvas.create_line(185, 115, 200, 115,
                           width=3, tags="face")

        canvas.create_text(255, 45, text="Zzz",
                           font=("Arial", 18, "bold"),
                           fill="#91A7D0", tags="face")

    # Happy
    elif stats["Happiness"] >= 90:
        for x in [100, 185]:
            canvas.create_arc(
                x, 105, x + 18, 125,
                start=0, extent=180,
                style=tk.ARC, width=3,
                tags="face"
            )

    # Normal eyes
    else:
        for x in [100, 185]:
            canvas.create_oval(
                x, 105, x + 15, 125,
                fill="#49352A", tags="face"
            )

            canvas.create_oval(
                x + 3, 108, x + 8, 113,
                fill="white", outline="",
                tags="face"
            )

    # Sad mouth
    if stats["Fullness"] < 30 or stats["Happiness"] < 30:
        canvas.create_arc(
            138, 143, 162, 160,
            start=0, extent=180,
            style=tk.ARC, width=2,
            tags="face"
        )

    # Happy mouth
    else:
        for x in [130, 150]:
            canvas.create_arc(
                x, 128, x + 20, 150,
                start=180, extent=180,
                style=tk.ARC, width=2,
                tags="face"
            )

    # Tears
    if stats["Happiness"] < 30:
        for x in [105, 190]:
            canvas.create_oval(
                x, 126, x + 7, 140,
                fill="#91C9F7", outline="",
                tags="face"
            )

    # Dirty face
    if stats["Cleanliness"] < 30:
        canvas.create_oval(
            120, 75, 135, 88,
            fill="#A67B5B", outline="",
            tags="face"
        )

        canvas.create_oval(
            170, 155, 185, 168,
            fill="#A67B5B", outline="",
            tags="face"
        )


update_face()
# Change the pet's name
def change_name():
    name = name_entry.get().strip()

    if name:
        title.config(text="My Pet: " + name)
        message.config(text="Hello! My name is " + name + "!")
        name_entry.delete(0, tk.END)
    else:
        message.config(text="Please enter a name!")


# Reset the pet
def reset_pet():
    stats["Fullness"] = 80
    stats["Happiness"] = 90
    stats["Energy"] = 70
    stats["Cleanliness"] = 85

    title.config(text="My Virtual Pet")
    message.config(text="Let's start again!")
    name_entry.delete(0, tk.END)

    update_status()


# Create name input area
name_frame = tk.Frame(root, bg="#FFF5E6")
name_frame.pack(pady=15)

name_entry = tk.Entry(
    name_frame,
    font=("Arial", 14),
    width=12
)
name_entry.pack(side="left", padx=5)

# Name button
tk.Button(
    name_frame,
    text="Set Name",
    font=("Arial", 13),
    command=change_name
).pack(side="left", padx=5)

# Reset button
tk.Button(
    name_frame,
    text="Reset",
    font=("Arial", 13),
    command=reset_pet
).pack(side="left", padx=5)
# Day and night cycle
is_day = True

def change_time():
    global is_day

    canvas.delete("weather")

    if is_day:
        # Night mode
        bg_color = "#293550"
        text_color = "#FFF5E6"

        # Draw the moon
        canvas.create_oval(
            25, 20, 65, 60,
            fill="#FFF2B2",
            outline="",
            tags="weather"
        )

        canvas.create_oval(
            38, 13, 75, 50,
            fill=bg_color,
            outline="",
            tags="weather"
        )

        # Draw stars
        stars = [(90, 15), (170, 20),
                 (260, 70), (20, 90)]

        for x, y in stars:
            canvas.create_text(
                x, y,
                text="★",
                font=("Arial", 13),
                fill="#FFF2B2",
                tags="weather"
            )

    else:
        # Day mode
        bg_color = "#FFF5E6"
        text_color = "#8B5E3C"

        # Draw the sun
        canvas.create_oval(
            20, 15, 60, 55,
            fill="#FFD166",
            outline="",
            tags="weather"
        )

    # Change background colors
    root.config(bg=bg_color)
    canvas.config(bg=bg_color)
    title.config(bg=bg_color, fg=text_color)
    message.config(bg=bg_color, fg=text_color)

    # Update all frames and labels
    for widget in root.winfo_children():
        if isinstance(widget, tk.Frame):
            widget.config(bg=bg_color)

            for child in widget.winfo_children():
                if isinstance(child, tk.Label):
                    child.config(
                        bg=bg_color,
                        fg=text_color
                    )

    is_day = not is_day

    # Change every 15 seconds
    root.after(15000, change_time)


# Draw the first sun
canvas.create_oval(
    20, 15, 60, 55,
    fill="#FFD166",
    outline="",
    tags="weather"
)

# Start the day and night cycle
root.after(15000, change_time)
root.mainloop()
