# My Virtual Pet Simulator

**Demo Video:** [Watch My Demo](VIDEO_LINK_HERE)

**Name:** Kathy Feng  
**Course:** CISC 121  
**Programming Language:** Python  
**Library:** Tkinter

## 1. Project Description

My Virtual Pet Simulator is an interactive Python application
that allows users to take care of a virtual orange cat.

The purpose of this project is to help users understand
responsibility, time management, and how different actions
affect a pet's needs.

Users need to balance four important needs of the cat:
fullness, happiness, energy, and cleanliness.

I chose this project because I enjoy combining programming
with art and animation. I wanted to create something that
is both educational and fun to interact with.

## 2. Features

- A virtual orange cat drawn using Tkinter Canvas.
- Four colourful status bars.
- Interactive feeding, playing, sleeping, and bathing buttons.
- Automatic status changes every 5 seconds.
- Different facial expressions based on the cat's needs.
- A day and night cycle every 15 seconds.
- A custom pet name feature.
- A reset button to restart the simulation.

## 3. How to Play

The user can take care of the cat by clicking different buttons.

| Button | Effect |
|--------|--------|
| Feed | Increases fullness by 20 |
| Play | Increases happiness by 15, decreases energy by 10 and fullness by 5 |
| Sleep | Increases energy by 25 and decreases fullness by 5 |
| Bath | Increases cleanliness by 25 and decreases happiness by 5 |
| Set Name | Changes the cat's name |
| Reset | Restores the original name and status values |

All status values are limited between 0 and 100.

The cat cannot play if its energy is below 10.

When a status becomes too low, the cat displays a message
or changes its facial expression to show what it needs.

## 4. Installation and Running Instructions

### Requirements

- Python 3
- Tkinter

No additional image files or third-party packages are required
if Tkinter is included in your Python installation.

### How to Run

1. Download or clone this GitHub repository.
2. Open the project folder in VS Code or a terminal.
3. Run the main.py file.

For macOS or Linux:

    python3 main.py

For Windows:

    python main.py

The application window will open automatically.

## 5. Programming Concepts

This project uses several Python programming concepts
that I learned in CISC 121.

- Functions to organize different pet actions.
- Dictionaries to store pet status values and colours.
- For loops to create status bars and draw facial features.
- If/else statements to control the cat's behaviour.
- Boolean variables to control the day and night cycle.
- Tkinter Canvas to draw the cat.
- The after() method to create timed events.

## 6. Lessons Learned

Through this project, I learned how to use Tkinter to
create an interactive graphical user interface.

I also learned how to connect buttons to Python functions
and update visual elements when the user interacts with them.

One of the most interesting things I learned was how to
use the after() method to make changes happen automatically
while the application is running.

I also developed a better understanding of how dictionaries,
loops, and conditional statements can work together in a
larger program.

## 7. Opportunities

In the future, I would like to improve this project by:

- Adding sound effects and background music.
- Adding more animations, such as blinking and walking.
- Allowing users to choose different pets.
- Creating a save and load system.
- Adding accessories and different backgrounds.

## 8. Wins

I am most proud of creating the cat using basic shapes
and Python code without using external images.

I also like how the cat's facial expressions change
depending on its needs. This makes the cat feel more alive
and helps users understand its condition.

Another feature I am proud of is the automatic day and
night cycle, which makes the application more visually
interesting.

As someone who is interested in both computing and
creative arts, I enjoyed bringing these two interests
together in this project.